/* Cureocity Fitness Hub — the Health Blueprint body.
   A frosted mannequin drawn on the GPU from soft shapes (no model file), with a teal glow inside it
   for the part being read, and a scan ring that crosses it. site.js loads this only on Home, when the
   section comes near, and drives it: CureBody(canvas) returns { render(state), project(point, state), resize(w, h, ratio) }. */
(() => {
  const VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  const FS = `
precision highp float;
uniform vec2 uRes;
uniform mat3 uRot;
uniform vec3 uCam;      // camera height, distance, lens
uniform float uOff;     // figure centre, px from the canvas centre
uniform float uScan, uScanA, uReveal, uTime;
uniform vec3 uWa, uWb;  // glow weights: core, joints, abdomen | head, muscles, limbs
const vec3 PIV = vec3(0., .9, 0.);
const vec3 TEAL = vec3(.05, .76, .68);

float smin(float a, float b, float k) { float h = max(k - abs(a - b), 0.) / k; return min(a, b) - h * h * k * .25; }
float sdEll(vec3 p, vec3 r) { float k0 = length(p / r); float k1 = length(p / (r * r)); return k0 * (k0 - 1.) / k1; }
float sdCap(vec3 p, vec3 a, vec3 b, float r) { vec3 pa = p - a, ba = b - a; float h = clamp(dot(pa, ba) / dot(ba, ba), 0., 1.); return length(pa - ba * h) - r; }
float sdTc(vec3 p, vec3 a, vec3 b, float ra, float rb) { vec3 pa = p - a, ba = b - a; float h = clamp(dot(pa, ba) / dot(ba, ba), 0., 1.); return length(pa - ba * h) - mix(ra, rb, h); }

float map(vec3 p) {
  vec3 q = vec3(abs(p.x), p.y, p.z);
  // head, jaw, neck
  float d = sdEll(p - vec3(0., 1.632, 0.), vec3(.071, .099, .085));
  d = smin(d, sdEll(p - vec3(0., 1.573, .018), vec3(.049, .052, .057)), .035);
  d = smin(d, sdCap(p, vec3(0., 1.45, -.014), vec3(0., 1.57, -.006), .037), .04);
  // torso: sloped shoulders, chest, waist, hips, seat
  float t = sdEll(p - vec3(0., 1.312, -.004), vec3(.13, .148, .088));
  t = smin(t, sdCap(q, vec3(0., 1.468, -.022), vec3(.128, 1.418, -.02), .04), .07);
  t = smin(t, sdEll(p - vec3(0., 1.105, 0.), vec3(.102, .13, .073)), .09);
  t = smin(t, sdEll(p - vec3(0., .955, -.006), vec3(.138, .1, .088)), .08);
  t = smin(t, sdEll(q - vec3(.058, .925, -.046), vec3(.066, .078, .058)), .05);
  d = smin(d, t, .045);
  // arms, hanging a little away from the body
  float a = sdEll(q - vec3(.156, 1.388, -.016), vec3(.047, .057, .049));
  a = smin(a, sdTc(q, vec3(.168, 1.385, -.016), vec3(.215, 1.13, -.03), .035, .028), .035);
  a = smin(a, sdTc(q, vec3(.215, 1.13, -.03), vec3(.246, .89, 0.), .027, .019), .025);
  a = smin(a, sdEll(q - vec3(.255, .82, .008), vec3(.018, .061, .035)), .03);
  d = smin(d, a, .03);
  // legs
  float l = sdTc(q, vec3(.082, .93, 0.), vec3(.078, .515, .01), .071, .046);
  l = smin(l, sdEll(q - vec3(.079, .515, .012), vec3(.041, .048, .044)), .04);
  l = smin(l, sdTc(q, vec3(.078, .515, .01), vec3(.074, .085, -.012), .043, .025), .035);
  l = smin(l, sdEll(q - vec3(.08, .38, -.022), vec3(.039, .095, .041)), .05);
  l = smin(l, sdEll(q - vec3(.079, .034, .04), vec3(.033, .032, .097)), .04);
  return smin(d, l, .055);
}

float glow(vec3 p) {
  vec3 q = vec3(abs(p.x), p.y, p.z);
  // the core, from the chest to the hips
  float g = uWa.x * smoothstep(.06, -.035, sdEll(p - vec3(0., 1.17, .004), vec3(.07, .235, .043)));
  // the limbs and the flanks, softly
  float lim = sdTc(q, vec3(.08, .9, 0.), vec3(.076, .14, -.008), .042, .018);
  lim = min(lim, sdTc(q, vec3(.17, 1.37, -.016), vec3(.25, .86, .004), .02, .011));
  lim = min(lim, sdEll(q - vec3(.086, 1.2, -.012), vec3(.026, .16, .04)));
  g += uWb.z * .26 * smoothstep(.04, -.025, lim);
  // muscles: thighs, calves, shoulders, upper arms, chest
  float mu = sdTc(q, vec3(.081, .88, .005), vec3(.079, .58, .008), .042, .03);
  mu = min(mu, sdEll(q - vec3(.08, .37, -.024), vec3(.026, .075, .027)));
  mu = min(mu, sdEll(q - vec3(.158, 1.38, -.016), vec3(.034, .042, .034)));
  mu = min(mu, sdTc(q, vec3(.175, 1.33, -.018), vec3(.208, 1.17, -.028), .024, .019));
  mu = min(mu, sdEll(q - vec3(.058, 1.335, .028), vec3(.05, .04, .026)));
  g += uWb.y * smoothstep(.034, -.016, mu);
  // joints and the spine
  float j = length(q - vec3(.165, 1.39, -.016)) - .021;
  j = min(j, length(q - vec3(.215, 1.13, -.03)) - .017);
  j = min(j, length(q - vec3(.082, .92, 0.)) - .023);
  j = min(j, length(q - vec3(.078, .515, .01)) - .021);
  j = min(j, length(q - vec3(.074, .085, -.012)) - .015);
  j = min(j, sdCap(p, vec3(0., .96, -.06), vec3(0., 1.58, -.028), .009));
  g += uWa.y * smoothstep(.024, -.008, j);
  // the abdomen: liver and gut
  float ab = sdEll(p - vec3(-.032, 1.17, .02), vec3(.064, .04, .04));
  ab = min(ab, sdEll(p - vec3(0., 1.04, .02), vec3(.064, .057, .04)));
  g += uWa.z * smoothstep(.03, -.015, ab);
  // the head
  g += uWb.x * 1.6 * smoothstep(.035, -.02, sdEll(p - vec3(0., 1.648, -.006), vec3(.052, .056, .06)));
  return g;
}

vec3 normal(vec3 p) {
  const vec2 e = vec2(.0012, -.0012);
  return normalize(e.xyy * map(p + e.xyy) + e.yyx * map(p + e.yyx) + e.yxy * map(p + e.yxy) + e.xxx * map(p + e.xxx));
}

vec2 box(vec3 ro, vec3 rd, vec3 lo, vec3 hi) {
  vec3 inv = 1. / rd, t0 = (lo - ro) * inv, t1 = (hi - ro) * inv;
  vec3 a = min(t0, t1), b = max(t0, t1);
  return vec2(max(max(a.x, a.y), a.z), min(min(b.x, b.y), b.z));
}

void main() {
  vec2 uv = (gl_FragCoord.xy - vec2(.5 * uRes.x + uOff, .5 * uRes.y)) / uRes.y;
  vec3 row = vec3(0., uCam.x, uCam.y), rdw = normalize(vec3(uv * uCam.z, -1.));
  vec3 ro = uRot * (row - PIV) + PIV, rd = uRot * rdw;
  mat3 back = mat3(uRot[0].x, uRot[1].x, uRot[2].x, uRot[0].y, uRot[1].y, uRot[2].y, uRot[0].z, uRot[1].z, uRot[2].z);

  float tHit = 1e9, minD = 1e9;
  vec2 bx = box(ro, rd, vec3(-.45, -.01, -.29), vec3(.45, 1.88, .29));   // the figure, plus room for its soft shadow
  if (bx.x < bx.y && bx.y > 0.) {
    float t = max(bx.x, 0.);
    for (int i = 0; i < 96; i++) {
      float d = map(ro + rd * t);
      minD = min(minD, d);
      if (d < .0007) { tHit = t; break; }
      t += d * .92;
      if (t > bx.y) break;
    }
  }

  vec3 col = vec3(0.); float al = 0.;
  if (tHit < 1e8) {
    vec3 p = ro + rd * tHit, n = normal(p), nw = back * n;
    vec3 L = normalize(vec3(-.38, .72, .58));
    float dif = clamp(dot(nw, L) * .5 + .5, 0., 1.); dif *= dif;
    float hemi = clamp(nw.y * .5 + .5, 0., 1.);
    float ao = 1., w = 1.;
    for (int i = 1; i <= 4; i++) { float h = .014 * float(i); ao -= (h - map(p + n * h)) * w * 9.; w *= .65; }
    ao = clamp(ao, 0., 1.);
    float fr = pow(1. - clamp(dot(nw, -rdw), 0., 1.), 3.);
    vec3 hv = normalize(L - rdw);
    float spec = pow(clamp(dot(nw, hv), 0., 1.), 20.) * .07;
    col = vec3(.976, .98, .982) * (.76 + .24 * dif) * mix(.9, 1., hemi) * (.7 + .3 * ao) + spec;
    col *= 1. - fr * .12;
    // the glow inside: march a little way in and gather the parts being read
    float acc = 0.;
    for (int i = 0; i < 22; i++) {
      vec3 pp = p + rd * (.004 + float(i) * .013);
      acc += glow(pp) * smoothstep(uReveal + .03, uReveal - .03, pp.y);
    }
    float g = 1. - exp(-acc * .013 * 18.);
    col = mix(col, TEAL * (.84 + .26 * dif) + spec * .6, g * .9);
    col = mix(col, vec3(.98, 1., 1.), fr * .22 * g);
    // the scan line and its contour lines, on the surface
    float dy = p.y - uScan;
    float line = exp(-dy * dy / .00011) * uScanA;
    float cl = smoothstep(.78, 1., 1. - abs(fract(p.y * 105.) * 2. - 1.)) * exp(-abs(dy) / .05) * uScanA;
    col = mix(col, TEAL * .9, cl * .32);
    col = mix(col, vec3(.72, 1., .95), line * .85);
    al = 1. - fr * .1;
  } else {
    // a soft shadow around the figure, and its feet on the floor
    float sh = .13 * exp(-max(minD, 0.) * 26.);
    if (rd.y < 0.) {
      float tf = -ro.y / rd.y; vec3 f = ro + rd * tf;
      float fp = exp(-dot((vec2(abs(f.x), f.z) - vec2(.086, .04)) / vec2(.07, .17), (vec2(abs(f.x), f.z) - vec2(.086, .04)) / vec2(.07, .17)) * 1.4);
      sh = max(sh, .3 * fp + .09 * exp(-dot(f.xz / vec2(.3, .24), f.xz / vec2(.3, .24)) * 2.));
    }
    col = vec3(.36, .38, .39); al = sh;
  }

  // the scan ring, in front of the figure or round its back
  if (uScanA > .002 && abs(rd.y) > 1e-4) {
    float tr = (uScan - ro.y) / rd.y;
    if (tr > 0.) {
      vec3 r = ro + rd * tr;
      float e = length(r.xz / vec2(1., .74));
      float ang = atan(r.z, r.x);
      float ring = exp(-pow((e - .34) / .0042, 2.)) + .55 * exp(-pow((e - .385) / .0028, 2.)) * step(.5, fract(ang * 7.64 + uTime * .12));
      float disc = smoothstep(.34, .05, e) * .07;
      float vis = tr < tHit ? 1. : .0;
      float ra = clamp((ring + disc) * uScanA * vis, 0., 1.);
      vec3 rc = mix(TEAL, vec3(.75, 1., .96), clamp(ring, 0., 1.) * .5);
      col = mix(col * al, rc, ra) / max(mix(al, 1., ra), 1e-4);
      al = mix(al, 1., ra);
    }
  }
  gl_FragColor = vec4(col * al, al);
}`;

  window.CureBody = canvas => {
    const gl = canvas.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false, depth: false, stencil: false, powerPreference: 'high-performance' });
    if (!gl) return null;
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return gl.getShaderParameter(s, gl.COMPILE_STATUS) ? s : (console.warn(gl.getShaderInfoLog(s)), null); };
    const vs = sh(gl.VERTEX_SHADER, VS), fs = sh(gl.FRAGMENT_SHADER, FS);
    if (!vs || !fs) return null;
    const pr = gl.createProgram(); gl.attachShader(pr, vs); gl.attachShader(pr, fs); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return null;
    gl.useProgram(pr);
    const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(pr, 'a'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    const U = {}; ['uRes', 'uRot', 'uCam', 'uOff', 'uScan', 'uScanA', 'uReveal', 'uTime', 'uWa', 'uWb'].forEach(n => { U[n] = gl.getUniformLocation(pr, n); });
    const PIV = [0, .9, 0];
    let W = 1, H = 1, R = 1;
    // world = Ry(yaw) Rx(pitch) (body - pivot) + pivot; the shader takes the inverse, Rx(-pitch) Ry(-yaw)
    const inv = (yaw, pitch) => {
      const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
      return [[cy, 0, -sy], [-sp * sy, cp, -sp * cy], [cp * sy, sp, cp * cy]]; // rows
    };
    const api = {
      cam: { y: .9, d: 6, k: .342 },
      resize(w, h, ratio) {
        W = w; H = h; R = ratio;
        canvas.width = Math.max(1, Math.round(w * ratio)); canvas.height = Math.max(1, Math.round(h * ratio));
        gl.viewport(0, 0, canvas.width, canvas.height);
      },
      render(s) {
        const m = inv(s.yaw, s.pitch);
        gl.uniform2f(U.uRes, canvas.width, canvas.height);
        gl.uniformMatrix3fv(U.uRot, false, new Float32Array([m[0][0], m[1][0], m[2][0], m[0][1], m[1][1], m[2][1], m[0][2], m[1][2], m[2][2]]));
        gl.uniform3f(U.uCam, api.cam.y, api.cam.d, api.cam.k);
        gl.uniform1f(U.uOff, (s.off || 0) * R);
        gl.uniform1f(U.uScan, s.scan); gl.uniform1f(U.uScanA, s.scanA); gl.uniform1f(U.uReveal, s.reveal); gl.uniform1f(U.uTime, s.t);
        gl.uniform3fv(U.uWa, s.wa); gl.uniform3fv(U.uWb, s.wb);
        gl.drawArrays(gl.TRIANGLES, 0, 3);
      },
      // a body-space point to CSS px inside the canvas, with its depth towards the viewer
      project(b, s) {
        const m = inv(s.yaw, s.pitch), v = [b[0] - PIV[0], b[1] - PIV[1], b[2] - PIV[2]];
        // world = transpose(m) * v + pivot
        const wx = m[0][0] * v[0] + m[1][0] * v[1] + m[2][0] * v[2];
        const wy = m[0][1] * v[0] + m[1][1] * v[1] + m[2][1] * v[2] + PIV[1];
        const wz = m[0][2] * v[0] + m[1][2] * v[1] + m[2][2] * v[2];
        const dz = api.cam.d - wz;
        return { x: W / 2 + (s.off || 0) + wx / dz / api.cam.k * H, y: H / 2 - (wy - api.cam.y) / dz / api.cam.k * H, z: wz };
      },
      gl
    };
    return api;
  };
})();
