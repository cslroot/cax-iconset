"""Original glyphs for the user's second October 25 acceptance list (A/B).
No product integration is implied. Existing published records are immutable.
"""
from core import p,r,c,g,accent,PALE,TEAL,INK
ADDITIONS={}
REQUIREMENTS=[]
PURPOSE_JA = {
    "reset": "設定を初期状態に戻し、変更した値を既定値で置き換えます。",
    "background-color": "モデルの背後に表示する背景の色を変更します。",
    "tree-node-expanded": "ツリーの子項目が展開されていることを示します。",
    "timeline": "アニメーションの時間軸上で再生位置や動作の順序を確認します。",
    "record": "モデルの動きをアニメーションとして記録します。",
    "loop": "最後まで再生したら先頭に戻り、繰り返し再生します。",
    "playback-speed": "アニメーションの進む速さを変更します。",
    "step-forward": "再生位置を次のステップに進めます。",
    "step-back": "再生位置を前のステップに戻します。",
    "rotate-selected-face": "選択した面の向きを回転で変更します。",
    "silhouette-edges": "すべての位相稜線を描く代わりに、視点に応じて変わるモデルの輪郭を表示します。",
    "ground-shadow": "床に落ちる影でモデルの接地位置や高さを確認します。",
    "shadow-maps": "光源からの深度を使い、物体が他の面に落とす影を描画します。",
    "selection-filter-component": "選択対象を部品単位に限定し、個々の面や稜線の選択を防ぎます。",
    "selection-filter-face": "選択対象を面だけに限定し、稜線や頂点の選択を防ぎます。",
    "selection-filter-face-edge": "選択対象を面と稜線に限定し、頂点を除外します。",
    "face-reblend": "隣接面を編集した後で既存の丸みを作り直します。",
    "copy-face-feature": "選択した面が構成する形状をフィーチャーとして複製します。",
    "sketch-fillet": "スケッチの角を円弧でつなぎ、丸みを付けます。",
    "sketch-chamfer": "スケッチの角を直線で切り落とします。",
    "sketch-radius-dimension": "スケッチの円や円弧に半径を指定する寸法を付けます。",
    "sketch-clear": "編集中のスケッチからすべての図形を削除します。",
    "edit-feature": "既存の形状を作成した操作の条件やパラメーターを変更します。",
    "attach-reference": "側面を参照先に追加し、形状の位置決めに使います。",
    "component-list": "組み立てを構成する部品を一覧で確認します。",
    "open-sheet-metal-sample": "板金加工の形状を確認できる作例を読み込みます。",
    "surface-lit": "光源と面の向きに基づく標準の陰影で形状を描画します。",
    "markup-freehand": "注目する箇所に手描きの線で注記を加えます。",
    "markup-circle": "注目する箇所を円で囲んで示します。",
    "markup-rectangle": "注目する範囲を長方形で囲んで示します。",
    "implicit-body": "関数の値で内外と境界を定義する立体を示します。",
    "sdf-convert": "形状から表面までの符号付き距離場を生成します。",
    "csg-tree": "立体の和・差・積の組み合わせを階層構造で確認します。",
    "lattice-gyroid": "周期的な曲面を使ってジャイロイド構造を生成します。",
    "lattice-rod": "棒状の部材を節点でつないで格子構造を生成します。",
    "pmi-edit": "製品の寸法や公差などの製造情報を変更します。",
    "pmi-associate": "寸法や公差などの製造情報を対象の面や稜線に結び付けます。",
    "quad-remesh": "既存のメッシュを四角形主体の要素に分割し直します。",
    "export-pptx-report": "解析結果をスライドにまとめてPPTX形式で保存します。",
    "mesh-settings": "解析用の要素の大きさや分割条件を指定します。",
    "mesh-refine-region": "指定した領域だけ要素を小さくして解析の解像度を上げます。",
    "boundary-layer": "壁面近くに層状の要素を作るため、層数や厚さを指定します。"
}

def add(domain,id,en,ja,meaning,body,section='A',role='command'):
    item=dict(id=id,name=en,nameJa=ja,description=meaning,descriptionJa=PURPOSE_JA[id],body=body,family=id,role=role,tags=[en.lower(),ja,'oct25-request'],sources=['cax-oct25-additional-request'])
    ADDITIONS.setdefault(domain,[]).append(item)
    REQUIREMENTS.append(dict(id=domain.lower()+'-'+id,section=section,meaning=meaning,nameJa=ja,status='new-art',consumer_ui_integrated=False))
def box():return p('M4 10 14 5 25 10 V22 L15 28 4 23Z',fill=PALE)+p('M4 10 15 16 25 10 M15 16 V28')
def cursor():return p('M20 19 V29 L23 26 26 29 28 27 25 24 H30Z',fill='white')
def pencil():return p('M16 26 18 20 26 12 30 16 22 24Z',fill=TEAL)+p('M18 20 22 24')
def page():return p('M5 3 H20 L27 10 V29 H5Z M20 3 V10 H27',fill=PALE)
add('CAD','rotate-selected-face','Rotate selected face','選択面を回転','Rotate a selected face about an axis; distinct from translating that face.',p('M5 15 14 11 V27 L5 30Z',fill=PALE)+p('M14 11 24 16 18 29 14 27Z',fill=TEAL)+accent('M6 9 A10 8 0 0 1 26 9 M22 6 26 9 29 5'))
add('CAD','silhouette-edges','Silhouette edges','シルエットエッジ表示','Show view-dependent silhouette contours, not all topological model edges.',p('M7 10 C7 2 25 2 25 10 V24 C25 31 7 31 7 24Z',fill=PALE)+p('M7 10 C7 17 25 17 25 10',stroke_dasharray='2 3')+accent('M7 10 V24 M25 10 V24',stroke_width=3))
add('CAD','ground-shadow','Ground shadow','床面の影','Show a shadow cast onto a floor plane rather than shadows between scene objects.',p('M2 24 14 18 30 24 18 30Z')+p('M10 25 Q19 18 27 25 Q20 30 10 25Z',fill=TEAL,stroke='none')+p('M7 9 14 5 21 9 V18 L14 22 7 18Z',fill=PALE)+p('M7 9 14 13 21 9 M14 13 V22'))
add('CAD','shadow-maps','Object shadow maps','シャドウマップ','Enable object-to-object shadow casting; distinct from an isolated floor shadow.',p('M18 4 H29 V28 H18Z',fill=PALE)+p('M19 15 27 19 V27 H19Z',fill=INK,stroke='none')+c(6,5,3,stroke=TEAL)+p('M8 9 23 23 M10 6 27 17',stroke=TEAL,stroke_dasharray='2 2')+r(7,15,10,12,1,fill=PALE))
add('CAD','selection-filter-component','Select components only','部品選択フィルタ','Restrict picking to whole assembly components, not individual faces.',box()+accent('M4 10 14 5 25 10 V22 L15 28 4 23Z',stroke_width=2.8)+cursor())
add('CAD','selection-filter-face','Select faces only','面選択フィルタ','Restrict picking to topological faces.',box()+p('M4 10 15 16 V28 L4 23Z',fill=TEAL)+cursor())
add('CAD','selection-filter-face-edge','Select faces and edges','面と稜線の選択フィルタ','Allow picking faces and edges together; not generic object selection.',p('M3 8 12 4 21 8 12 13Z',fill=TEAL)+p('M3 8 V20 L12 25 21 20 V8 M12 13 V25')+accent('M3 20 12 25 21 20',stroke_width=3.5)+cursor())
add('CAD','face-reblend','Reblend faces','面のフィレット付け直し','Reconstruct a blend after editing neighboring faces rather than create a first fillet.',p('M4 27 V14 Q4 7 11 7 H23 V27Z',fill=PALE)+accent('M4 17 Q4 7 14 7',stroke_width=3)+p('M16 19 A7 7 0 1 0 29 20 M25 20 H29 V16',stroke=TEAL))
add('CAD','copy-face-feature','Copy face feature','面形状フィーチャーのコピー','Copy a face-defined feature to another location, not a linear pattern.',p('M3 9 H15 V22 H3Z M6 9 V5 H12 V9',fill=PALE)+p('M18 17 H29 V29 H18Z M21 17 V13 H27 V17',fill=PALE)+accent('M17 5 H25 V10 M22 7 25 10 28 7'))
add('CAD','sketch-fillet','Sketch fillet','スケッチの角丸め','Replace a planar sketch corner by a tangent arc, not a solid-edge fillet.',p('M5 28 V5 H28',stroke_dasharray='2 3')+accent('M5 27 V17 A12 12 0 0 1 17 5 H28',stroke_width=2.8)+c(5,17,1.6,fill='white')+c(17,5,1.6,fill='white'))
add('CAD','sketch-chamfer','Sketch chamfer','スケッチの面取り','Replace a planar sketch corner by a straight bevel segment.',p('M5 28 V5 H28',stroke_dasharray='2 3')+p('M5 28 V17 M17 5 H28')+accent('M5 17 17 5',stroke_width=3)+c(5,17,1.6,fill='white')+c(17,5,1.6,fill='white'))
add('CAD','sketch-radius-dimension','Sketch radius dimension','スケッチ半径寸法','Dimension the radius from a circle or arc center to its curve.',p('M5 25 A13 13 0 1 1 27 24')+c(16,16,1.8,fill=INK)+accent('M16 16 25 7 M20 8 25 7 24 12')+p('M5 29 V21 H8 Q12 21 12 24 Q12 26 8 26 H5 M8 26 12 29'))
add('CAD','sketch-clear','Clear sketch','スケッチを全消去','Remove all geometry in the active sketch, not delete the sketch object.',r(3,3,23,25,1)+p('M6 21 12 7 20 21Z',stroke_dasharray='2 2')+p('M16 23 23 16 30 23 24 29 H22Z',fill=PALE)+accent('M18 21 25 28 M22 29 H30'))
add('CAD','edit-feature','Edit feature','フィーチャーを編集','Open a feature definition for editing; simplified silhouette for 16px tree-row buttons.',r(3,5,16,22,2,fill=PALE)+p('M7 10 H14 M7 15 H12')+pencil())
add('CAD','attach-reference','Attach side reference','側面参照を追加','Attach a side reference to a feature or part, not a generic hyperlink.',p('M3 7 H14 V27 H3Z',fill=PALE)+p('M19 4 H28 V24 H19Z',stroke_dasharray='2 2')+accent('M11 17 H24 M20 13 24 17 20 21'))
add('CAD','component-list','Component list','部品一覧','Show a list of assembly components rather than create a single part.',r(3,3,26,26,2)+''.join(r(6,y,5,5,1,fill=PALE)+accent(f'M15 {y+2.5} H25') for y in [6,14,22]))
add('CAD','open-sheet-metal-sample','Open sheet-metal sample','板金サンプルを開く','Open a sheet-metal example, distinct from the general sample chooser.',p('M3 11 V7 H12 L15 10 H28 V28 H3Z',fill=PALE)+p('M8 24 V15 Q8 12 11 12 H23 V16 H13 V24Z',fill='white')+accent('M19 20 H29 M26 17 29 20 26 23'))
add('Common','reset','Reset to defaults','既定値に戻す','Restore default settings rather than refresh or reload current data.',p('M6 11 A11 11 0 1 1 5 23')+accent('M6 4 V11 H13')+c(17,17,4,fill=PALE)+p('M14 17 H20'))
add('Common','background-color','Background color','背景色','Choose the viewport background color, not the object material color.',r(3,3,26,26,2)+p('M4 20 28 8 V28 H4Z',fill=PALE,stroke='none')+p('M10 9 17 3 25 11 18 18Z',fill=TEAL)+p('M9 10 18 19 M8 22 H18')+p('M25 18 Q31 25 25 27 Q19 25 25 18Z',fill=TEAL))
add('CAD','surface-lit','Scene-lit surface','通常ライティング','Shade surfaces using scene lighting, distinct from matcap and zebra analysis.',c(13,20,9,fill=PALE)+p('M6 16 Q18 12 18 27',stroke=TEAL,stroke_width=3)+c(25,6,3,stroke=TEAL)+accent('M25 1 V2 M25 10 V12 M20 6 H18 M29 6 H31 M21 2 20 1'))
add('CAD','markup-freehand','Freehand markup','フリーハンドマークアップ','Draw a freehand review annotation, not an editable sketch spline.',accent('M3 25 C4 8 14 6 11 17 S17 27 21 16',stroke_width=2.5)+p('M20 12 26 4 30 7 24 15 19 17Z',fill=PALE))
add('CAD','markup-circle','Circle markup','円マークアップ','Draw a circular review annotation without creating sketch geometry.',c(14,16,10,stroke=TEAL,stroke_width=2.5)+p('M21 23 26 18 30 22 25 27 20 28Z',fill=PALE))
add('CAD','markup-rectangle','Rectangle markup','矩形マークアップ','Draw a rectangular review annotation without creating sketch geometry.',r(3,6,23,20,1,stroke=TEAL,stroke_width=2.5)+p('M21 23 26 18 30 22 25 27 20 28Z',fill=PALE))
add('CAE','export-pptx-report','Export PowerPoint report','PowerPointレポート出力','Export an analysis report as a PowerPoint presentation, not an HTML report.',r(3,4,26,18,1,fill=PALE)+p('M16 22 V29 M10 29 H22 M7 17 V11 H10 V17 M14 17 V8 H17 V17')+accent('M21 14 H30 M27 11 30 14 27 17'))
add('Common','tree-node-expanded','Expanded tree node','ツリー展開マーク','Indicate an expanded tree node; a downward disclosure chevron.',p('M7 11 16 20 25 11',stroke=TEAL,stroke_width=3),role='status')
# B: future features, original geometry distinct from generic existing commands.
add('CAD','implicit-body','Implicit body','陰関数ボディ','Represent an implicit isosurface rather than an exact boundary representation.',p('M4 20 C0 9 12 4 17 9 C25 1 33 16 25 23 C23 32 8 31 4 20Z',fill=PALE)+accent('M8 19 C6 12 14 11 17 14 C23 8 27 18 21 22 C15 27 9 24 8 19Z')+c(16,19,2,fill=TEAL),'B',role='object')
add('CAD','sdf-convert','Convert to signed distance field','SDFへ変換','Convert geometry to a signed distance field; not SDFormat robot export.',r(3,5,8,20,1,fill=PALE)+accent('M12 15 H21 M18 12 21 15 18 18')+p('M24 4 C16 7 16 25 24 28 M28 5 C21 9 21 23 28 27 M30 10 C27 13 27 19 30 22'),'B')
add('CAD','csg-tree','CSG operation tree','CSG演算ツリー','Inspect constructive-solid-geometry operands and Boolean operations.',r(11,3,10,8,1,fill=PALE)+accent('M16 5 V9 M13 7 H19')+p('M16 11 V17 H6 V22 M16 17 H26 V22')+r(2,22,8,7,1,fill=PALE)+c(26,25,4,stroke=TEAL),'B')
add('CAD','lattice-gyroid','Gyroid lattice','ジャイロイド格子','Create a smooth triply periodic gyroid-style lattice rather than rod struts.',r(3,3,26,26,2)+accent('M4 10 C10 2 13 18 20 10 S27 5 28 10 M4 22 C10 14 13 30 20 22 S27 17 28 22 M10 4 C2 10 18 13 10 20 S5 27 10 28 M22 4 C14 10 30 13 22 20 S17 27 22 28'),'B')
add('CAD','lattice-rod','Rod lattice','ロッド格子','Create connected straight lattice struts, distinct from a gyroid sheet lattice.',p('M5 6 16 4 27 6 25 25 16 29 7 25Z')+accent('M5 6 25 25 M27 6 7 25 M16 4 V29 M7 25 H25',stroke_width=2.5)+''.join(c(x,y,2,fill=PALE) for x,y in [(5,6),(16,4),(27,6),(7,25),(16,29),(25,25)]),'B')
add('CAE','mesh-settings','Mesh settings','メッシュ設定','Configure mesh generation parameters rather than solver settings.',p('M3 5 H17 V26 H3Z M3 5 17 16 3 26 M3 16 H17')+p('M22 4 V28 M28 4 V28')+r(19,9,6,4,1,fill=TEAL)+r(25,20,6,4,1,fill=TEAL),'B')
add('CAE','mesh-refine-region','Refine mesh region','領域メッシュ細分化','Apply local mesh refinement inside a selected region.',r(3,3,26,26,1)+p('M3 16 H29 M16 3 V29 M3 3 29 29 M3 29 29 3')+r(16,16,13,13,1,fill=PALE,stroke=TEAL)+accent('M16 22 H29 M22 16 V29 M16 16 29 29 M16 29 29 16'),'B')
add('CAE','boundary-layer','Boundary layer controls','境界層設定','Configure layered cells next to a wall, not a generic tetrahedral mesh.',p('M3 27 Q16 17 29 27',stroke_width=3)+accent('M3 23 Q16 13 29 23 M3 18 Q16 8 29 18 M3 11 Q16 1 29 11')+p('M8 24 V8 M16 21 V5 M24 24 V8'),'B')
add('Common','timeline','Timeline','タイムライン','Open the time axis and keyframe track for animation.',p('M4 4 V28 H30 M10 24 V28 M18 24 V28 M26 24 V28')+r(5,8,24,5,1,fill=PALE)+accent('M16 3 V22')+p('M12 3 H20 L16 8Z',fill=TEAL)+p('M9 16 12 19 9 22 6 19Z M25 16 28 19 25 22 22 19Z',fill=PALE),'B')
add('Common','record','Record animation','アニメーション記録','Start recording animation or keyframe capture; not playback.',c(16,16,12)+c(16,16,7,fill=TEAL,stroke=TEAL),'B')
add('Common','loop','Loop playback','ループ再生','Repeat animation playback rather than reset its parameters.',accent('M5 12 V8 H27 M23 4 27 8 23 12 M27 20 V24 H5 M9 20 5 24 9 28')+p('M13 11 21 16 13 21Z',fill=PALE),'B')
add('Common','playback-speed','Playback speed','再生速度','Adjust the animation time multiplier without changing recorded motion.',p('M5 25 A13 13 0 1 1 27 25 M6 24 H26')+accent('M16 21 24 10')+c(16,21,2,fill=TEAL)+p('M6 13 9 15 M14 5 V9 M25 15 28 13'),'B')
add('Common','step-forward','Step forward','1ステップ進む','Advance animation by one frame or discrete step.',p('M5 6 21 16 5 26Z',fill=PALE)+accent('M26 5 V27',stroke_width=3),'B')
add('Common','step-back','Step backward','1ステップ戻る','Move animation back by one frame or discrete step.',p('M27 6 11 16 27 26Z',fill=PALE)+accent('M6 5 V27',stroke_width=3),'B')
add('CAD','pmi-edit','Edit PMI','PMIを編集','Edit a product-manufacturing annotation, not geometry parameters.',r(3,5,23,10,1,fill=PALE)+p('M10 5 V15 M5 10 H8 M14 8 H23 M14 12 H20 M5 21 H13')+pencil(),'B')
add('CAD','pmi-associate','Associate PMI','PMIを形状へ関連付け','Associate a PMI annotation to an explicit geometric target.',r(3,3,20,8,1,fill=PALE)+p('M9 3 V11 M12 7 H20 M7 11 V20 H17')+p('M17 18 24 14 30 18 V26 L24 30 17 26Z',fill=PALE)+accent('M17 18 24 22 30 18 M24 22 V30')+c(17,20,2,fill=TEAL),'B')
add('CAD','quad-remesh','Quad remesh','四角形リメッシュ','Remesh a surface into a quadrilateral layout, distinct from generic remeshing.',p('M3 8 Q15 1 29 7 L27 26 Q15 31 3 25Z',fill=PALE)+accent('M11 5 Q15 16 11 28 M21 5 Q25 16 20 28 M3 15 Q15 9 28 14 M3 21 Q15 17 27 20'),'B')
