"""three.js without a screen: what runs in Node and what needs a
headless browser, what to watch out for, the API and tested recipes,
from the three.js r186 documentation in ~/Projects/zzz/docs/three,
tested with three 0.186.1 in Node 26. The typesetting keeps what fits
into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "three.js",
    "version": "r186",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running three.js headless", "chapters": [
    {"title": "Everything but pixels", "weight": 0, "blocks": [
        ("text", "In Node three.js does maths, scene graphs, geometry, "
                 "raycasting, curves, animation and model import and "
                 "export. Drawing needs WebGL or WebGPU: a browser."),
        code("npm install three@0.186.1",
             "npm install -D @types/three",
             "node scene.mjs"),
    ]},
    {"title": "Imports", "weight": 0.05, "blocks": [
        code("import * as THREE from 'three';",
             "import { OBJExporter } from",
             "  'three/addons/exporters/" ,
             "    OBJExporter.js';",
             "import * as T from",
             "  'three/webgpu';",
             "import { color } from",
             "  'three/tsl';"),
        ("text", "Addons come from `three/addons/…`; "
                 "`examples/js` and `three.min.js` are gone, and "
                 "`require('three')` warns: use ES modules."),
    ]},
    {"title": "Pixels in a headless browser", "weight": 0.1, "blocks": [
        ("text", "Render in headless Firefox or Chromium (WebGL "
                 "works), then read the canvas. Screenshots of a WebGL "
                 "canvas need `preserveDrawingBuffer: true`, or reading "
                 "the pixels in the frame that drew them:"),
        code("new THREE.WebGLRenderer({",
             "  antialias: true,",
             "  preserveDrawingBuffer: true })",
             "canvas.toDataURL('image/png')"),
    ]},
    {"title": "Bundle for Node", "weight": 0.15, "blocks": [
        code("npx esbuild scene.ts --bundle \\",
             "  --platform=node --format=esm \\",
             "  --packages=external \\",
             "  --outdir=build",
             "node build/scene.js"),
        ("text", "or run `.ts` with Node 26 directly."),
    ]},
    {"title": "glTF in Node", "weight": 0.2, "blocks": [
        ("text", "`GLTFExporter` and `GLTFLoader` use the browser's "
                 "`FileReader` and `ProgressEvent`; Node 26 lacks both. "
                 "Small shims of a few lines fix it; OBJ and STL need "
                 "none."),
    ]},
    {"title": "r186 in short", "weight": 0.25, "blocks": [
        ("bullets", [
            "`THREE.Clock` is deprecated: `THREE.Timer`, with "
            "`timer.update()` every frame.",
            "`WebGPURenderer` falls back to WebGL 2; node materials "
            "and TSL replace `onBeforeCompile`.",
            "Colour management is on: CSS and hex colours are sRGB, "
            "stored linear.",
            "Lights use physical intensities.",
        ]),
    ]},
    {"title": "A browser scene", "weight": 0.3, "blocks": [
        code("const r = new THREE.WebGLRenderer(",
             "  { antialias: true });",
             "r.setPixelRatio(Math.min(",
             "  devicePixelRatio, 2));",
             "r.setAnimationLoop(t => {",
             "  mesh.rotation.y = t / 1000;",
             "  r.render(scene, camera);",
             "});"),
    ]},
    {"title": "The shims for glTF", "weight": 0.2, "blocks": [
        code("globalThis.ProgressEvent ??=",
             "  class extends Event {",
             "    constructor(t, i = {}) {",
             "      super(t);",
             "      Object.assign(this, i); } };",
             "globalThis.FileReader ??= class {",
             "  readAsArrayBuffer(b) {",
             "    b.arrayBuffer().then(x => {",
             "      this.result = x;",
             "      this.onloadend?.(); }); }",
             "};"),
        ("text", "Enough for `GLTFExporter` with `binary: true`."),
    ]},
    {"title": "A screenshot", "weight": 0.3, "blocks": [
        code("firefox --headless \\",
             "  --window-size=1280,800 \\",
             "  --screenshot shot.png \\",
             "  http://localhost:5173/"),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Radians", "weight": 0, "blocks": [
        ("text", "Angles are radians: `rotation.y = 90` spins 14 turns "
                 "and a bit. `THREE.MathUtils.degToRad(90)`."),
    ]},
    {"title": "Vectors change in place", "weight": 0.05, "blocks": [
        ("text", "`a.add(b)` changes `a` and returns it: the start "
                 "point moves too. `a.clone().add(b)`. `position`, "
                 "`rotation`, `quaternion` and `scale` cannot be "
                 "assigned: `.set()`, `.copy()`."),
    ]},
    {"title": "Stale matrices and bounds", "weight": 0.1, "blocks": [
        ("bullets", [
            "`matrixWorld` is updated by `render()`: before a raycast "
            "in Node call `updateMatrixWorld()`.",
            "Bounding spheres are cached: "
            "`computeBoundingSphere()` after editing vertices, or the "
            "object vanishes at screen edges.",
            "`needsUpdate = true` only uploads data again.",
            "`InstancedMesh` bounds too, after moving instances.",
        ]),
    ]},
    {"title": "One parent", "weight": 0.1, "blocks": [
        ("text", "`group.add(o)` moves `o` from its old parent. "
                 "`clone()` it, or use `InstancedMesh`. Removing while "
                 "iterating `children` skips half: `clear()`, or loop "
                 "over `[...children]`."),
    ]},
    {"title": "Shared materials", "weight": 0.15, "blocks": [
        ("text", "Meshes that share a material change colour together: "
                 "`material.clone()`, or per-instance colours."),
    ]},
    {"title": "Colours", "weight": 0.15, "blocks": [
        ("text", "Hex and CSS colours are sRGB, `Color` stores linear. "
                 "Colour textures (`map`, `emissiveMap`) need "
                 "`colorSpace = THREE.SRGBColorSpace`; normal and "
                 "roughness maps stay linear. GLTFLoader sets this."),
    ]},
    {"title": "Cameras", "weight": 0.2, "blocks": [
        ("text", "After changing `aspect`, `fov`, `near`, `far` or "
                 "`zoom`: `updateProjectionMatrix()`. `lookAt` points "
                 "an object's +Z at the target, a camera's -Z."),
    ]},
    {"title": "Euler angles", "weight": 0.25, "blocks": [
        ("text", "The order matters, and angles read back are not the "
                 "ones you set. Keep your own angles, or use "
                 "quaternions."),
    ]},
    {"title": "Memory", "weight": 0.25, "blocks": [
        ("text", "`scene.remove()` frees no GPU memory: `dispose()` "
                 "geometries, materials and textures. Allocate no "
                 "vectors in the render loop; reuse them."),
    ]},
    {"title": "Light and shadow", "weight": 0.3, "blocks": [
        ("bullets", [
            "`MeshBasicMaterial` and `MeshNormalMaterial` ignore "
            "lights.",
            "Shadows need `renderer.shadowMap.enabled`, "
            "`light.castShadow`, `castShadow`/`receiveShadow` and a "
            "shadow camera that covers the scene.",
            "Transparency sorts per object: `depthWrite: false`, "
            "`alphaTest`, `renderOrder`.",
            "1 unit is 1 metre for glTF and physical lights.",
        ]),
    ]},
    {"title": "Node Buffers into loaders", "weight": 0.2, "blocks": [
        ("text", "`readFileSync(f).buffer` may be a shared pool: a "
                 "684-byte STL came in a 65 600-byte ArrayBuffer and "
                 "`STLLoader` threw \"Offset is outside the bounds\". "
                 "Copy it: `new Uint8Array(buf).buffer`."),
    ]},
    {"title": "Good habits", "weight": 0.35, "blocks": [
        ("bullets", [
            "reuse vectors and matrices in loops",
            "`THREE.Timer` for time steps",
            "`InstancedMesh` for many equal objects",
            "`dispose()` what you remove",
            "`userData` for your own data, `layers` for visibility",
        ]),
    ]},
]}

API = {"title": "Headless API", "chapters": [
    {"title": "Maths", "weight": 0, "blocks": [
        code("const a =",
             "  new THREE.Vector3(1, 2, 3);",
             "a.clone().add(b); a.dot(b);",
             "a.distanceTo(b); a.lerp(b, 0.5);",
             "const m = new THREE.Matrix4()",
             "  .compose(pos, quat, scale);",
             "p.applyMatrix4(m);",
             "q.slerpQuaternions(q1, q2, 0.5);",
             "THREE.MathUtils.clamp(x, 0, 10);"),
    ]},
    {"title": "Scene graph", "weight": 0.05, "blocks": [
        code("const car = new THREE.Group();",
             "car.add(wheel);",
             "car.updateMatrixWorld();",
             "wheel.getWorldPosition(v);",
             "scene.traverse(o => { });",
             "scene.getObjectByName('wheel');"),
        ("text", "`userData` holds your own data; `layers` choose "
                 "what a camera or ray sees."),
    ]},
    {"title": "Geometry", "weight": 0.1, "blocks": [
        code("const g =",
             "  new THREE.BufferGeometry();",
             "g.setAttribute('position',",
             "  new THREE.BufferAttribute(",
             "    new Float32Array(xyz), 3));",
             "g.setIndex([0, 1, 2, 2, 3, 0]);",
             "g.computeVertexNormals();",
             "g.computeBoundingBox();"),
        ("text", "`mergeGeometries` and `mergeVertices` from "
                 "`BufferGeometryUtils`: 276 vertices became 50."),
    ]},
    {"title": "Raycasting", "weight": 0.15, "blocks": [
        code("const ray = new THREE.Raycaster();",
             "ray.setFromCamera(",
             "  new THREE.Vector2(x, y), cam);",
             "const hits = ray.intersectObjects(",
             "  scene.children, true);",
             "hits[0]?.object.name"),
        ("text", "`x, y` from -1 to 1. A ray exactly along an edge "
                 "returns two hits."),
    ]},
    {"title": "Curves and shapes", "weight": 0.2, "blocks": [
        ("terms", [
            ("CatmullRomCurve3", "a smooth path through points"),
            ("getPointAt(t)", "by length; `getTangentAt(t)`"),
            ("TubeGeometry", "a tube along a curve"),
            ("ExtrudeGeometry", "a 2D `Shape` given depth"),
        ]),
    ]},
    {"title": "Animation", "weight": 0.25, "blocks": [
        code("const track =",
             "  new THREE.NumberKeyframeTrack(",
             "    '.position[y]', [0, 1],",
             "    [0, 3]);",
             "const clip = new THREE",
             "  .AnimationClip('up', 1,",
             "    [track]);",
             "const mixer =",
             "  new THREE.AnimationMixer(obj);",
             "mixer.clipAction(clip).play();",
             "mixer.update(0.5); // y = 1.5"),
        ("text", "Without a render loop, step time yourself."),
    ]},
    {"title": "Instancing", "weight": 0.3, "blocks": [
        code("const im = new THREE",
             "  .InstancedMesh(geo, mat, 1000);",
             "im.setMatrixAt(i, m);",
             "im.setColorAt(i, color);",
             "im.instanceMatrix",
             "  .needsUpdate = true;"),
        ("text", "A thousand objects, one draw call."),
    ]},
    {"title": "Materials", "weight": 0.2, "blocks": [
        ("terms", [
            ("MeshStandardMaterial", "PBR: `roughness`, `metalness`"),
            ("MeshPhysicalMaterial", "`transmission`, `clearcoat`"),
            ("MeshBasicMaterial", "unlit, flat colour"),
            ("LineBasicMaterial", "for `Line`, `LineSegments`"),
            ("PointsMaterial", "for `Points`, with `size`"),
        ]),
        code("const c =",
             "  new THREE.Color('#ff8800');",
             "c.getHexString() // 'ff8800'",
             "c.r // linear: 1"),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Export OBJ and STL", "weight": 0, "blocks": [
        code("model.updateMatrixWorld();",
             "writeFileSync('m.obj',",
             "  new OBJExporter().parse(model));",
             "const stl = new STLExporter()",
             "  .parse(model, { binary: true });",
             "writeFileSync('m.stl',",
             "  new Uint8Array(stl.buffer));"),
    ]},
    {"title": "Export glTF", "weight": 0.05, "blocks": [
        code("const glb = await",
             "  new GLTFExporter().parseAsync(",
             "    model, { binary: true });",
             "writeFileSync('m.glb',",
             "  new Uint8Array(glb));"),
        ("text", "In Node with the two shims; JSON `.gltf` embeds "
                 "data URLs and needs `readAsDataURL` as well."),
    ]},
    {"title": "Load a model", "weight": 0.1, "blocks": [
        code("const obj = new OBJLoader()",
             "  .parse(readFileSync('m.obj',",
             "    'utf8'));",
             "const geo = new STLLoader().parse(",
             "  new Uint8Array(readFileSync(",
             "    'm.stl')).buffer);",
             "const gltf = await",
             "  new GLTFLoader()",
             "    .parseAsync(text, '');"),
    ]},
    {"title": "Measure a model", "weight": 0.15, "blocks": [
        code("const box = new THREE.Box3()",
             "  .setFromObject(model);",
             "const size = box.getSize(",
             "  new THREE.Vector3());",
             "const centre = box.getCenter(",
             "  new THREE.Vector3());"),
    ]},
    {"title": "Free a mesh", "weight": 0.3, "blocks": [
        code("mesh.removeFromParent();",
             "mesh.geometry.dispose();",
             "mesh.material.map?.dispose();",
             "mesh.material.dispose();"),
    ]},
    {"title": "Frame the camera", "weight": 0.2, "blocks": [
        code("const r = box.getBoundingSphere(",
             "  new THREE.Sphere()).radius;",
             "const d = r / Math.sin(",
             "  THREE.MathUtils.degToRad(",
             "    cam.fov / 2));",
             "cam.position.copy(centre)",
             "  .add(new THREE.Vector3(",
             "    0, 0, d));",
             "cam.near = d / 100;",
             "cam.far = d * 10;",
             "cam.updateProjectionMatrix();"),
    ]},
    {"title": "Points along a path", "weight": 0.25, "blocks": [
        code("const c = new THREE",
             "  .CatmullRomCurve3(points);",
             "const pts =",
             "  c.getSpacedPoints(100); // 101",
             "c.getLength()",
             "obj.position.copy(",
             "  c.getPointAt(t));",
             "obj.lookAt(c.getPointAt(",
             "  Math.min(t + 0.01, 1)));"),
    ]},
    {"title": "Merge into one mesh", "weight": 0.2, "blocks": [
        code("import { mergeGeometries,",
             "  mergeVertices } from",
             "  'three/addons/utils/" ,
             "    BufferGeometryUtils.js';",
             "const g = mergeVertices(",
             "  mergeGeometries(parts));",
             "// one draw call, welded points"),
    ]},
    {"title": "Turn about an axis", "weight": 0.25, "blocks": [
        code("const up = new THREE.Vector3(",
             "  0, 1, 0);",
             "o.rotateOnWorldAxis(up,",
             "  Math.PI / 2);",
             "// twice: rotation (-π, 0, -π)"),
    ]},
    {"title": "A line through points", "weight": 0.3, "blocks": [
        code("const line = new THREE.Line(",
             "  new THREE.BufferGeometry()",
             "    .setFromPoints(pts),",
             "  new THREE.LineBasicMaterial(",
             "    { color: 'cyan' }));"),
    ]},
]}

DOCUMENT = {
    "title": "three.js headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
