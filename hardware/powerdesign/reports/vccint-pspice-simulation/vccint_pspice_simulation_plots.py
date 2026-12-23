"""Extract the archived PSpice 23.1 analog run with --extract, or plot its CSV."""
import hashlib
import struct
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path.home() / '.copilot/skills/engineering-report-generator/scripts'))
import sci_style as ss

ROOT = Path(__file__).resolve().parent
CSV = ROOT / 'vccint_pspice_simulation_data.csv'
DAT = ROOT.parent / 'vccint-first-simulation/pspice/TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.dat'
NAMES = 'Time V(VOUT) I(Rload) I(L1:IN) I(L2:IN) V(SW) V(SW_P2) V(PGOOD) V(PGOOD_P2) V(VSHARE) V(PVIN) V(SYNC) V(VDD5) V(VDD5_P2)'.split()


def extract():
    b = DAT.read_bytes()
    if hashlib.sha256(b).hexdigest() != 'a071e936449ed3265ab9a71a2286131f98b0ce02314c95b21f665ac3d5f7b2d2':
        raise ValueError('This decoder is scoped to the archived run. Use the CSV for replay.')
    pos = 780
    count = struct.unpack_from('<I', b, pos)[0]
    pos += 4
    rows = struct.unpack_from('<I', b, b.index(b'NumberofAnalogRows') + 19)[0]
    aliases = {}
    for col in range(count):
        kind, width, n = struct.unpack_from('<III', b, pos)
        assert (kind, width) == (1, 8)
        pos += 12
        for _ in range(n):
            length = struct.unpack_from('<I', b, pos)[0]
            pos += 4
            aliases[b[pos:pos+length].decode()] = col
            pos += length + 1
    offsets = np.frombuffer(b, '<u8', count, pos + 8)

    def trace(name):
        p = int(offsets[aliases[name]])
        blocks = []
        while p:
            nxt, capacity = struct.unpack_from('<QQ', b, p)
            assert not nxt or nxt > p
            # The first two doubles are block metadata, not waveform samples.
            blocks.append(np.frombuffer(b, '<f8', capacity, p + 32))
            p = nxt
        return np.concatenate(blocks)[:rows]

    data = np.column_stack([trace(name) for name in NAMES])
    for i in (1, 2):
        assert np.max(np.abs(trace(f'I(L{i}:IN)') + trace(f'I(L{i}:OUT)'))) < 1e-5
    np.savetxt(CSV, data, delimiter=',', header=','.join(NAMES), comments='', fmt='%.15g')


def edges(t, v):
    i = np.flatnonzero((v[:-1] < 6) & (v[1:] >= 6))
    return t[i] + (6 - v[i]) * (t[i+1] - t[i]) / (v[i+1] - v[i])


if '--extract' in sys.argv:
    extract()
x = np.loadtxt(CSV, skiprows=1, delimiter=',').T
t, v, load, a, b, sw1, sw2 = x[:7]
assert np.all(np.diff(t) >= 0) and np.allclose(t[[0, -1]], [2e-4, 3e-4], atol=1e-12)
assert np.max(abs(v - load * .017)) < 1e-6
print('rows, max dt, load residual', len(t), np.diff(t).max(), np.max(abs(v-load*.017)))
for name, y in zip(NAMES, x):
    print(name, y.min(), np.trapezoid(y, t) / np.ptp(t), y.max())
e1, e2 = edges(t, sw1), edges(t, sw2)
for e in (e1, e2):
    print('rises, kHz, period range (us)', len(e), (len(e)-1)/np.ptp(e)/1e3, np.diff(e).min()*1e6, np.diff(e).max()*1e6)
start, end = e1[-21], e1[-1]
idx = (t > start) & (t < end)
tw = np.r_[start, t[idx], end]
print('20 cycles', start, end, idx.sum())
for name, y in zip(NAMES, x):
    z = np.interp(tw, t, y)
    print(name, z.min(), np.trapezoid(z,tw)/np.ptp(tw), z.max(), np.ptp(z))
for s, current in [(sw1,a),(sw2,b)]:
    print('volt-second residual (V)', (np.trapezoid(s-v-.0015*current,t)-270e-9*(current[-1]-current[0]))/np.ptp(t))
print('phase angles', [round(360*(q-l)/(r-l),2) for l,r in zip(e1[-21:-1],e1[-20:]) for q in e2 if l<=q<r])
print('kHz (20 periods)', 20/np.ptp(tw)/1000)
print('cycle p-p range (mV)', np.array([np.ptp(v[(t>=l)&(t<r)]) for l,r in zip(e1[-21:-1],e1[-20:])]).min()*1000, max(np.ptp(v[(t>=l)&(t<r)]) for l,r in zip(e1[-21:-1],e1[-20:]))*1000)
ic = a + b - load
print('charge vs ESR-corrected delta (mV)', np.trapezoid(ic,t)/.0015*1000, np.diff((v-.0015*ic)[[0,-1]])*1000)
print('reference means', np.trapezoid((ref := np.loadtxt(ROOT / 'att_003_ti_reference.csv',delimiter=',',skiprows=1).T)[1:],ref[0])/np.ptp(ref[0]))
ss.apply('double')
colors = [ss.CATEGORICAL[0], ss.CATEGORICAL[3]]
ss.grayscale_check(colors)
fig, ax = plt.subplots(3, 1, figsize=ss.figsize('double', height_mm=139), layout='constrained')
for panel, series, ylabel in zip(ax, [[(v*1000,'VOUT')],[(a,'L1'),(b,'L2')],[(sw1,'SW1'),(sw2,'SW2')]], ['Output (mV)','Current (A)','Switch node (V)']):
    use = t >= 294e-6 if panel is ax[2] else slice(None)
    for j,(y,label) in enumerate(series):
        panel.plot(t[use]*1e6,y[use],ss.LINESTYLES[j],color=colors[j],label=label,marker=ss.MARKERS[j],markevery=0.18)
    ss.style_axes(panel, xlabel='Time (µs)',ylabel=ylabel)
    panel.set_xlim(294 if panel is ax[2] else 200,300)
    panel.legend(loc='upper right',ncol=2)
ss.panels(fig,ax,'ABC',x=-.09,y=1.01)
file = ROOT / 'fig_001_steady_state_en.pdf'
ss.save(fig,file,also_png=True,dpi=300)
print(ss.output_size_mm(file),ss.output_size_mm(file.with_suffix('.png'),dpi=300))
