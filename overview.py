"""Summarize measured throughput and local workload evidence by machine."""
from collections import defaultdict
import csv

from compare import ROOT, MACHINES


def rows(name):
    with (ROOT / 'data' / f'{name}.csv').open(encoding='utf-8') as source:
        return list(csv.DictReader(source))


# Only unify historical labels with a known equivalent. Preserve adapter, draft,
# placement and quantization differences, including the merged Cyber weights.
MODELS = {
    'Qwen2.5-7B-Q4_K_M': 'Qwen2.5-7B-Instruct-Q4_K_M',
    'Qwen4-35B-UD-Q4_K_XL': 'Qwen4-35B-A3B-UD-Q4_K_XL',
    'Qwen4 35B UD-Q4_K_XL + Cyber': 'Qwen4-35B-A3B-UD-Q4_K_XL-Cyber',
    'Qwen4 35B dealign Q4_K_M': 'Qwen4-35B-dealign-Q4_K_M',
    'Nano 95B-UD-Q4_K_XL': 'Nano-95B-UD-Q4_K_XL',
    'NemoChonk-Nano-95B-UD-Q4_K_XL': 'Nano-95B-UD-Q4_K_XL',
    'Qwen3.8 Flash 125B-UD-IQ3_XXS': 'Qwen3.8-Flash-Next-UD-IQ3_XXS',
    'Qwen3-Coder-Next · Uncensored-Q4_K_M': 'Qwen3-Coder-Next-abliterated-Q4_K_M',
    'Mistral 5 Nano · NemoChonk-UD-Q4_K_XL': 'Nano-95B-UD-Q4_K_XL',
    'Qwen4 35B dealignai-Q4_K_M': 'Qwen4-35B-dealign-Q4_K_M',
    'Qwen4 35B + Cyber-UD-Q4_K_XL': 'Qwen4-35B-A3B-UD-Q4_K_XL-Cyber',
}
ENGINES = {
    'hip': 'llama-hip', 'vulkan': 'llama-vulkan', 'cpu': 'llama-cpu',
    'gufoDF': 'gufo-dflash2', 'gufoMTP': 'gufo-mtp', 'gufoDev': 'gufo-resident-mtp',
    'gufo-off': 'gufo', 'strata-hip': 'strata', 'mayaOpen': 'maya-open',
    'dealign-vulkan-cpu': 'llama-vulkan', 'dealign-hip-cpu': 'llama-hip',
    'dealign-hipEngine': 'hipEngine',
}


def profile(machine, model, engine, gpus):
    model = MODELS.get(model, model.replace(' ', '-'))
    engine = ENGINES.get(engine, engine)
    if model.startswith('Nano-95B-') and engine == 'gufo-mtp':
        engine = 'gufo-streamed-mtp'
    return machine, model, engine, int(gpus)


def archived_key(r):
    model = r['model']
    if 'quant' in r:
        model += '-' + r['quant']
    return profile(r['machine'], model, r['engine'], 0 if r['engine'] == 'cpu' else 1)


def archive(profiles):
    for r in rows('inference'):
        entry = profiles[archived_key(r)]
        if r['pp512']:
            entry.update(pp512=r['pp512'], tg128=r['tg128'])
        entry['http'] = r['decode_wall_tps']
        entry['exact'] = f"Exact checks {r['correct']}/{r['possible']} ({r['id']})"
    for r in rows('agents'):
        entry = profiles[archived_key(r)]
        entry['tools'] = f"Tools {r['answer_matches']}/{r['requests']} ({r['id']})"
    for r in rows('throughput'):
        entry = profiles[archived_key(r)]
        entry.update({k: v for k, v in r.items() if v and k in ('pp512', 'tg128', 'pp4096', 'pp65536', 'pp262144')})
    for r in rows('deep-research'):
        key = profile(r['machine'], r['model'], r['engine'], r['gpus'])
        profiles[key]['research'] = 'Research pipeline'
    for r in rows('nano'):
        engine, variant, *_ = r['profile'].split('-')
        if variant == 'ud':
            if engine == 'maya' and 'sampled' in r['profile']:
                name = 'maya-open' if r['profile'].endswith('-off') else 'maya'
                profiles[profile(r['machine'], 'Nano-95B-UD-Q4_K_XL', name, 1)]['http'] = r['tps']
            continue
        variant = {'l': 'Maya-L-MXFP4', 'm': 'Maya-M-IQ3_S'}.get(variant, variant)
        key = profile(r['machine'], 'Nano-95B-' + variant, engine, 1)
        profiles[key]['http'] = r['tps']
        profiles[key]['tools'] = f"Tools {r['tool_answers']}/7 ({r['id']})"


def workload(r):
    """Keep task scores separate from prompt and decode rates."""
    suite, metrics = r['config']['suite'], r['metrics']
    if 'answers' in metrics:
        task = 'Guided' if suite == 'guided' else 'Tools'
        return f"{task} {metrics['answers']}/{metrics['cases']} · {metrics['first_s']:.2f} s first"
    if suite == 'coding':
        return f"Code {metrics['monitor'] + metrics['logs']}/200"
    if 'skills' in metrics:
        return f"Skills {metrics['skills']}/{metrics['possible']}"
    if suite == 'search':
        return f"Search · {r['config']['harness']}"
    return suite


def portable(profiles, records):
    # The run ID includes UTC start time. Keep the newest measured value
    # for each test, without averaging across builds or prompt settings.
    for r in sorted(records, key=lambda r: r['id']):
        config = r['config']
        key = profile(r['machine'], config['weights'], r['engine'], r['gpus'])
        entry = profiles[key]
        suite = config['suite']
        if suite in ('synthetic', 'pp'):
            for metric, value in r['metrics'].items():
                entry[metric] = f'{value:.2f}'
            if suite == 'pp' and r['metrics']:
                sizes = ', '.join(k[2:] for k in r['metrics'])
                entry['pp'] = f'Prompt lengths {sizes}'
            if not r['metrics']:
                entry['failed'] = 'PP failed'
        else:
            task = 'tools' if suite in ('agent', 'dealign-agent', 'nano', 'early-agent') else suite
            entry[task] = workload(r)
            if r['metrics'].get('tps') is not None:
                entry['http'] = f"{r['metrics']['tps']:.2f}"


def overview(records):
    profiles = defaultdict(dict)
    archive(profiles)
    portable(profiles, records)
    notes = {}
    for r in rows('use-cases'):
        key = profile(r['machine'], r['model'], r['engine'], r['gpus'])
        if key in notes or key not in profiles or not r['note'].strip():
            raise ValueError(f'Duplicate, unmatched or empty use-case note for {key}')
        notes[key] = r['note'].replace('|', r'\|')
    sections = []
    for machine in MACHINES:
        lines = ['| Model · weights | Engine | GPUs | PP512 | TP128 | PP4K | PP64K | PP256K | HTTP | Local use and observations |',
                 '|---|---|---:|---:|---:|---:|---:|---:|---:|---|']
        for key, entry in sorted(profiles.items(), key=lambda p: (p[0][1].lower(), p[0][2:])):
            host, model, engine, gpus = key
            if host != machine:
                continue
            note = notes.get(key)
            if not note:
                tasks = ('coding', 'guided', 'tools', 'v3', 'v4', 'v6', 'exact', 'research', 'search', 'pp')
                observations = [entry[t] for t in tasks if t in entry]
                note = ' · '.join(observations[:2])
                if not note:
                    note = entry.get('failed', 'Throughput only')
            values = [entry.get(k, '—') for k in ('pp512', 'tg128', 'pp4096', 'pp65536', 'pp262144', 'http')]
            lines.append('| ' + ' | '.join([model, engine, str(gpus), *values, note]) + ' |')
        sections.append(f"### {machine}\n\n" + '\n'.join(lines))
    return '\n\n'.join(sections)
