frames[]        → 每帧：filename / frame{x,y,w,h} / duration(ms)
meta.size       → 整张图集尺寸
meta.frameTags  → 动画名 + from/to 帧号  ← 靠 --list-tags 才有
meta.layers     → 图层列表            ← 靠 --list-layers 才有
meta.slices     → 切片               ← 靠 --list-slices 才有

$ase = 'D:\CXDownload\Work\Aseprite\aseprite.exe'
$src = 'D:\Work\Aseprite\gamejam-content\角色\Role-idle.aseprite'
$out = 'D:\Work\Aseprite\gamejam-content\角色\export'
New-Item -ItemType Directory -Force $out | Out-Null
& $ase -b $src --sheet "$out\idle.png" --sheet-type horizontal --data "$out\idle.json" --format json-array --list-tags