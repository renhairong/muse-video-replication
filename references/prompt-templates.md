# Muse prompt templates

Use the matching structure below in the given order. Preserve the headings and required fields; fill them from inspected source evidence. The examples in braces are placeholders and must not remain in the final prompt. Keep all prompt text in the user's requested language (Chinese by default for this user).

## Direction wording rule

For every hand action, identify the screen side from the viewer's perspective and map it to anatomical side from body orientation: when facing the camera, viewer-right is the character's left and viewer-left the character's right; when facing away, viewer-right is the character's right and viewer-left the character's left. Example: `抬起观众视角画面右侧的手（人物自身左手），从画面右边缘移向右耳后`; do not write only `右手`. Write both labels together, e.g. `观众视角画面右侧的手（人物自身的左手）`. If body orientation cannot be established, omit the anatomical label. Keep the nonacting hand still unless the source shows it moving. Do not include uncertainty statements, caveats, or analysis notes in generation prompts; keep useful evidence limitations in the separate breakdown. Keep this convention in the action timeline, camera/composition notes, and negative constraints.

## 微生理档 — close-up, portrait, selfie, one shot

Target length: 1,200–3,500 Chinese characters unless the user gives another definition. Use the source's actual aspect ratio and duration. The conventional 9:16 / 24fps values in the example are defaults only when supported by source or requested by user; never override measured orientation without saying so.

```text
严格以上传参考图作为第 0 帧，用它锁定人物骨相、妆发、服装、构图、曝光与背景层级。
生成一条时长严格为 {精确秒数<=10.0} 秒、{实测画幅或指定画幅}、{帧率}fps 的写实一镜到底视频。所有方位均以观看者视角为准。

【开场构图与机位运镜】
{设备定位：手机前置固定支架 / 手持轻呼吸漂移}，全程不切镜、不使用数字变焦。
开场构图锚点：头顶位于画高 {X%}，双眼连线在画高 {Y1%} 到 {Y2%}，左眼约画宽 {X1%}、右眼约画宽 {X2%}，肩线在画高 {S%}。
中后段位移：{标明第 T 秒头顶/眼线变化；只写画面可确认的构图变化与对应动作}。

【人物骨相、肤质与恒定锚点】
{若脸部可见：按证据写成年年龄段、脸型/下颌/下巴、眉形、眼型/眼睑/瞳色/眼距、鼻梁/鼻尖、唇形/唇色、肤质/妆容、发型/发色/长度/刘海；不只写“成年女性”，不补入无依据身份特征。若参考里没有脸、但成片需要脸：写出具体且连贯的原创面貌设定，并注明这是生成设定，不是对原片面貌的还原}。
恒定锚点：{挑出 2 到 3 个全程不变且可见的小细节，例如：左耳一枚小银耳钉、右颊一颗浅棕小痣、锁骨处一条细金链；也可选固定的发夹、衣领细边、肩带/纽扣/刺绣等。只选在多个时间点都能确认存在的细节，不为凑数添加原片没有的痣、饰品或服装元素；左右位置以观众视角描述}。

【场景、光线与真实画质缺陷】
{前中后景层级、主光源方向与色温、高光与阴影落点、可见噪点/柔化/快动作轻动态拖影}。

【逐秒微动作时间轴】
0.00–{t1} 秒｜{节拍名}：{起始眼神落点、呼吸微伏与静止留白}。
{t1}–{t2} 秒｜{节拍名}：{按眼球先动 -> 眼皮慢半拍 -> 头部跟转 -> 发丝滞后写动作；没有发生的动作不添加}。
{t2}–{t3} 秒｜{节拍名}：{写清动作手的观众视角画面侧及映射后的人物自身左右手、从哪一侧入画、移动路径/接触点/表情转折和眨眼时间；另一只手保持静止，除非原片显示它也在动作}。
{t3}–{dur} 秒｜{收尾定格}：{最终视线余势与平稳收尾}。

【声音与连续性】
{可核验的环境底噪 + 有证据的精确秒数拟音/轻呼吸声 + 实测音乐类别与 BPM 或明确无配乐 + 无对白/是否对口型}。

【负面限制清单】
禁止换脸、五官比例漂移、过度磨皮、蜡像皮肤、多手指、恒定锚点消失、突然切镜、数字变焦、慢动作、文字、字幕、水印、Logo、边框。{补充本片特定负面限制；涉及左右动作时可明确禁止水平镜像、禁止左右手互换或禁止动作改到画面另一侧}。
```

Do not force eye-line coordinates if no face is visible in frame zero. In that case note that the face is absent and use measurable visible anchors for the opening; facial coordinates can be described at the first frame where the face appears. Coordinate values must be read from the 10% grid, not guessed to false precision. Keep the facial description consistent between I2V and T2V. When inventing a face because none is visible in the source, make it concrete (for example, adult age range, face outline, brows, eye shape and eyelids, iris color, nose, lips, skin/makeup and hair) and clearly mark it as an original design rather than a recovered source fact.

## 强动词档 — full-body dance, fast multi-shot, segmented clip

Target length: 500–1,200 Chinese characters per segment unless the user specifies otherwise. Use the measured source aspect ratio, segment duration and frame rate. Keep the `【主体与恒定锁定】` paragraph byte-for-byte identical across segments.

```text
严格以上传参考图作为第 0 帧，保持人物、穿搭、机位与场景高度一致。
（若为分段第 2 段加这一句：本段为全片第 2 段，时长 {seg_dur} 秒，严格延续上一段同一人物、服装、发型、场景与光线，动作时间轴从 0.00 秒起算。）
生成一条 {时长<=10.0} 秒、{实测画幅或指定画幅}、{帧率}fps 的 {固定机位全身实拍 / 多镜头卡点短片}。左右方位以观众视角为准。

【主体与恒定锁定】
{具体人物描述：成年年龄段；脸型/下颌；眉形；眼型/眼睑/瞳色；鼻梁/鼻尖；唇形/唇色；肤质/妆容；发型/发色/长度/刘海；穿搭版型与面料；至少 2 个可观察恒定锚点。不只写“成年女性”。锚点例子：左耳小银耳钉、右颊浅棕小痣、锁骨细金链、固定发夹、衣领滚边、肩带/纽扣/刺绣。只选原片多个时刻都能确认存在的细节，不添加原片中没有的标记或饰品；左右以观众视角为准。脸可见时据实描述；脸不可见但生成需要时写明确原创面貌设定，并标明非源片取证结论。A/B 两套提示词的人物描述保持一致；多段长片各段必须一字不改原样复用此段}。

【场景与光影质感】
{地点、背景陈设、主光方向与色温、手机直出颗粒与轻动态模糊；仅写可观察细节}。

【镜头与剪辑逻辑】
{一镜到底或在精确第 X.XX 秒硬切；全身镜写清头顶与脚底是否完整入画；实时 1 倍速无慢放}。

【分段节拍时间轴】
- 0.00–{t1} 秒：{强动词描述重心移动，标清动作手的观众视角画面侧及映射后的人物自身左右手、手臂/腰胯/步伐轨迹与视线；未动作的手保持静止}。
- {t1}–{t2} 秒：{核心卡点爆发、转身甩发或切镜/换装动作；手部动作标清画面侧和映射后的人物自身左右手，另一只手保持静止除非原片显示其动作}。
- {t2}–{t3} 秒：{物理惯性回落、衣摆与发丝随动；保持动作发生在同一侧或说明切换依据}。
- {t3}–{dur} 秒：{定格姿势与表情收尾}。

【声音与节奏】
{具体环境底噪 + 有证据的精准秒数点击/脚步拟音 + 实测音乐类别与 BPM 或明确无配乐 + 无对白}。

【否定清单】
禁止换脸、多手指、肢体穿模、脚底打滑、头脚裁切、道具瞬移、背景多余镜面分身、衣物异常变形、过度磨皮、慢动作、文字、字幕、水印、Logo。{补充本片特定负面限制}。
```

For sources whose aspect ratio is not 9:16, substitute the measured aspect ratio unless the user explicitly requests a different output. Preserve the template order and field intent while making no unsupported action or audio claims.

For both modes, facial specificity improves identity consistency: state visible anatomy and styling in concrete terms instead of generic praise or labels. Do not overfit invented detail to the source when the face is absent. In that case the detailed face is a deliberate generation choice, not evidence about the unseen person.
