"""Tạo DXF và SVG 1:1 theo mm cho vành Ø230 có 8 ô.
Kiểm tra biên dạng, vị trí lỗ, diện tích và bề rộng nan sau khi xuất.
"""
from pathlib import Path
from math import pi, sin, cos, sqrt, tan
import cmath
import ezdxf
import numpy as np
from xml.etree import ElementTree as ET
from shapely.geometry import Polygon, Point
from ezdxf.path import make_path
from ezdxf import bbox
name = 'Vanh-mica-D230-8-o'
D = 230
R = 115
holes = [(24, 0), (0, 24), (-24, 0), (0, -24)]
local = [(x, y, 1.6) for x, y in holes] + [(0, 0, 6.5), (0, 0, R)]
circles = [(x + R, y + R, r) for x, y, r in local]
count = 8
ang = 2 * pi / count
# Bán kính mép trong và mép ngoài của các ô khoét.
ri, ro = (45, 103)
# Bán kính góc lượn và nửa chiều rộng nan.
f = 7
b = 6

def middle(z, e, t):
    return (z + e) / 2 if abs(t) < 1e-09 else z + (e - z) * (0.5 - 0.5j * tan(t / 4))

def window(i):
    """Dựng một ô bằng các đoạn thẳng và cung tròn tiếp tuyến, rồi xoay theo chỉ số i."""
    u = cmath.exp(ang * 1j)

    def mirror(z):
        return u * z.conjugate()
    ci = complex(sqrt((ri + f) ** 2 - (b + f) ** 2), b + f)
    co = complex(sqrt((ro - f) ** 2 - (b + f) ** 2), b + f)
    ai, ao = (cmath.phase(ci), cmath.phase(co))
    a = ci - 1j * f
    c = co - 1j * f
    d = co * (ro / (ro - f))
    g = ci * (ri / (ri + f))
    ps = [a, c, d, mirror(d), mirror(c), mirror(a), mirror(g), g]
    cs = [None, co, 0, mirror(co), None, mirror(ci), 0, ci]
    ts = [0, pi / 2 + ao, ang - 2 * ao, pi / 2 + ao, 0, pi / 2 - ai, -ang + 2 * ai, pi / 2 - ai]
    result = []
    for j, t in enumerate(ts):
        s = ps[j]
        e = ps[(j + 1) % len(ps)]
        if t:
            k = cs[j]
            assert abs(k + (s - k) * cmath.exp(1j * t) - e) < 1e-09
            assert abs(k + (s - k) * cmath.exp(0.5j * t) - middle(s, e, t)) < 1e-09
        result.append((s * u ** i, e * u ** i, t))
    return result
wins = [window(i) for i in range(count)]

def radius(z, e, t):
    return abs(e - z) / (2 * sin(abs(t) * 0.5)) if t else 0

def area(path):
    """Diện tích đa giác dây cung cộng diện tích có dấu của các viên phân."""
    return sum((((s.conjugate() * e).imag + radius(s, e, t) ** 2 * (t - sin(t))) * 0.5 for s, e, t in path))
solid = pi * (R ** 2 - 6.5 ** 2 - 4 * 1.6 ** 2)
removed = sum((area(w) for w in wins))
remaining = solid - removed
saving = 100 * removed / solid

def svgxy(z):
    return f'{R + z.real:.8f} {R - z.imag:.8f}'

def command(s, e, t):
    if not t:
        return 'L ' + svgxy(e)
    r = radius(s, e, t)
    return f'A {r:.6f} {r:.6f} 0 0 {int(t < 0)} ' + svgxy(e)

def export(p):
    """Ghi cả hai định dạng và đọc lại để kiểm tra."""
    p.mkdir(exist_ok=True, parents=True)
    doc = ezdxf.new('R2010', units=4)
    doc.layers.add('CUT', color=7)
    m = doc.modelspace()
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{D}mm" height="{D}mm" viewBox="0 0 {D} {D}" overflow="visible">', '  <g id="CUT" fill="none" stroke="black" stroke-width="0.01">']

    def circ(x, y, r):
        m.add_circle((x, y, 0), r, dxfattribs={'layer': 'CUT'})
        lines.append(f'    <circle cx="{x:g}" cy="{D - y:g}" r="{r:g}"/>')
    for coords in circles[:-1]:
        circ(*coords)
    for w in wins:
        m.add_lwpolyline([(s.real + R, s.imag + R, tan(t / 4)) for s, e, t in w], format='xyb', close=True, dxfattribs={'layer': 'CUT'})
        path = 'M ' + svgxy(w[0][0]) + ' ' + ' '.join((command(*seg) for seg in w)) + ' Z'
        lines.append(f'    <path d="{path}"/>')
    circ(*circles[-1])
    lines += ['  </g>', '</svg>']
    (p / (name + '.svg')).write_text('\n'.join(lines) + '\n', encoding='utf-8')
    m.reset_extents((0, 0, 0), (D, D, 0))
    m.dxf.limmin = (0, 0)
    m.dxf.limmax = (D, D)
    doc.header['$EXTMIN'] = (0, 0, 0)
    doc.header['$EXTMAX'] = (D, D, 0)
    doc.header['$INSBASE'] = (0, 0, 0)
    doc.header['$MEASUREMENT'] = 1
    doc.set_modelspace_vport(height=D + 20, center=(R, R))
    doc.saveas(p / (name + '.dxf'))
    d = ezdxf.readfile(p / (name + '.dxf'))
    audit = d.audit()
    assert not audit.has_errors and (not audit.fixes) and (d.units == 4)
    space = d.modelspace()

    def cs(ms):
        return [(k.dxf.center.x, k.dxf.center.y, k.dxf.radius) for k in ms.query('CIRCLE')]
    assert cs(space) == circles
    assert len(space) == 14 and all((k.dxf.layer == 'CUT' for k in space))
    bb = bbox.extents(space)
    assert tuple(bb.extmin) == (0, 0, 0) and tuple(bb.extmax) == (D, D, 0)
    polys = []
    for i, item in enumerate(space.query('LWPOLYLINE')):
        assert item.closed and len(item) == 8
        assert np.allclose(item.get_points(format='xyb'), [(s.real + R, s.imag + R, tan(t / 4)) for s, e, t in wins[i]])
        pts = [(pt.x - R, pt.y - R) for pt in make_path(item).flattening(0.0005, segments=16)]
        w = Polygon(pts)
        assert w.is_valid
        assert abs(w.area - area(wins[i])) < 0.1
        assert abs(Point(0, 0).distance(w) - ri) < 0.005 and abs(max((abs(complex(*xy)) for xy in pts)) - ro) < 0.005
        polys.append(w)
    mind = min((a.distance(b) for i, a in enumerate(polys) for b in polys[i + 1:]))
    assert abs(mind - 12) < 0.001 and len(polys) == 8
    root = ET.parse(p / (name + '.svg')).getroot()
    assert root.get('width') == root.get('height') == '230mm' and root.get('viewBox') == '0 0 230 230'
    assert [(float(c.get('cx')), D - float(c.get('cy')), float(c.get('r'))) for c in root.findall('.//{*}circle')] == circles
    curves = root.findall('.//{*}path')
    assert len(curves) == 8 and all((a.get('d').endswith('Z') for a in curves))
    print(f'{p.resolve()} · {remaining:.2f} mm² · giảm {saving:.2f}% · nan {mind:.2f} mm')
if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', nargs='?', type=Path, default=Path('export'), help='Thư mục đích cho hai bản cắt')
    args = parser.parse_args()
    if any(((args.output / (name + suffix)).exists() for suffix in ('.dxf', '.svg'))):
        parser.error('Hãy chọn thư mục khác để giữ nguyên các tệp đã có.')
    export(args.output)
