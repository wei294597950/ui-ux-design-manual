# 动效与交互剧本

先问“用户刚才动了什么？结果在哪里？还能反悔吗？”优先把最重要的一次操作做完整。静止状态也必须看得懂结果。没有反馈、方向、连续性或叙事价值的动画可以删掉。

## 节奏按任务分配

- **连续输入与高频操作**：输入、拖拽、键盘移动和滚动直接跟手，不对每一帧插值。焦点和选中立即更新。按下可在 70–110ms 内压暗或短移，释放约 120–180ms。工具栏不要每次点击都缩放文字。
- **局部关系**：开关、指示条、排序、折叠约 140–240ms。使用者追踪的是同一个物体，保住它的位置、尺寸或轨迹中的至少一个。距离越远通常越慢，但不要让人等下一步。
- **空间切换**：抽屉、预览、详情约 200–340ms，进场减速，离场稍短、向来源退回。已有对象双向切换用平滑加减速。可打断，反向从当前画面开始，不闪回起点。
- **叙事动作**：作品集、产品页可以给一次有信息增量的主变化 360–650ms，例如镜头从整机推进到要讲的部件。正文、导航和首要动作立即可用。不要给每个区块都设同一种淡入。
- **弹性**只用在有惯性的物体，如拖拽松手或卡片归位。先让物体停稳，再按气质允许一次很小的越界。支付、警告、读数和长段文字不弹。时长是起点，按距离、频率、设备实测调整。

## 可直接改写的剧本

### 1. 模板舞台：用变化证明价值

点选另一组数据 → 选中标记立即更新 → 保持卡片外框、标题和字段基线不变，仅变化的值短暂交叉淡换 → 展示可复制或编辑的结果。不要每次重建整张卡。若切换的是**模板**而非数据，才让两张卡沿选择方向交接主位，远侧缩小、降低对比、不挡点击。

方向键、可见前后按钮和触控使用同一选择状态。快速连按以最后一次为准，不排队播放。滑动不能阻断纵向滚动。窄屏可只留主卡和下一张边缘；减少动态效果时直接切换并保留位置提示。

### 2. 精密工具：从选择到生效

选中对象 → 轮廓立即显现 → 属性区标题同步更换，焦点留在当前操作处 → 拖动滑块实时预览 → 松手合并为一次可撤销变更。取消或 `pointercancel` 回滚预览。浮层从触发处出现，不推动画布。键盘有步进和数值输入，不强迫拖拽。

表格筛选时保留表头与当前条件；异步期间保留旧结果并标注更新中，丢弃过期响应。排序移动只用于少量、可追踪的行；大表立即更新并保留选择，不让数百行飞动。

### 3. 品牌长页：按阅读进度讲一件事

把叙事拆成「全貌 → 关键细节 → 使用结果」。每段只改变与文案相关的一个焦点，如放大镜头至接口，接着在同一位置显示连接结果。画面与说明共享章节状态。可用原生滚动与局部 `sticky`，仅在有足够高度时固定。向上滚动能自然回看，滚轮、触摸、键盘、锚点和浏览器返回不被劫持。

窄屏、低性能、缺少素材或减少动态效果时，改为带图注的静态序列。不开 JS 也能看见首屏内容。自动运动持续超过 5 秒且与其他内容并列时提供暂停、停止或隐藏机制；避免闪烁。不要用全屏加载动画掩盖慢资源。

### 4. 异步提交：手感来自真实状态

点击保存 → 立即反馈并防重复提交 → 请求未结束时原位标记“保存中”，不改变按钮宽度 → 成功显示真实结果或更新时间 → 失败保留输入，指出问题并允许重试。不要伪造百分比或提前播放成功动画。可逆动作可乐观更新并提供撤销；不可逆动作先确认，等待服务端结果。

状态变化用合适的 `role="status"` 等通知辅助技术；不要每帧播报。短操作无需闪一下骨架屏。长等待按数据形态选保留旧内容、骨架或实际进度。错误不能只靠短暂 Toast。

### 5. 抽屉和折叠：进退成对

侧栏从所在边进入，遮罩只淡变，关时反向。模态打开后焦点进入并限制在内部，背景不可操作；关闭可用 Esc 与可见按钮，返回触发点或合适的后继元素。非模态检查器不锁住其余页面。折叠优先原生 `details`；自定义时同步 `aria-expanded`、内容可见性与焦点，不让收起的链接仍能 Tab 到。

## 实现基线

先用项目现有的 CSS、原生 API 或动效库。只有复杂时间线、手势或共享元素确有需要时才引入新依赖。下面是局部示例：无动效时状态也完整，时长可由主题覆盖。

```css
.action {
  --press-time: 90ms;
  --release-time: 160ms;
  --settle: cubic-bezier(.2, .8, .2, 1);
  color: var(--on-action);
  background-color: var(--action);
}
.action:focus-visible { outline: 2px solid var(--focus); outline-offset: 3px; }
@media (hover: hover) and (pointer: fine) {
  .action:enabled:hover { background-color: var(--action-hover); }
}
.action:enabled:active { background-color: var(--action-pressed); }
.action:disabled { color: var(--on-disabled); background-color: var(--disabled); }
@media (prefers-reduced-motion: no-preference) {
  .action {
    transition: transform var(--release-time) var(--settle),
                background-color var(--release-time) ease-out;
  }
  .action:enabled:active {
    transform: translateY(1px);
    transition-duration: var(--press-time);
  }
}
```

以下是局部指示条的 Web Animations API 示例。`bar` 是独立装饰层，不承载焦点或内容。先提交真实选中状态并更新语义，再用它连接旧位置和新位置。`x` 相对同一定位容器，单位为 CSS px。仅在选择变更时测量，不在滚动每帧测量。

```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
function moveIndicator(bar, x, width, duration = 190) {
  const before = bar.getBoundingClientRect();
  bar.getAnimations().forEach(animation => animation.cancel());
  bar.style.left = `${x}px`;
  bar.style.width = `${width}px`;
  bar.style.transformOrigin = 'left center';
  const after = bar.getBoundingClientRect();
  if (reduce.matches || !before.width || !after.width || !duration) return;
  const dx = before.left - after.left;
  bar.animate([
    { transform: `translateX(${dx}px) scaleX(${before.width / after.width})` },
    { transform: 'none' }
  ], { duration, easing: 'cubic-bezier(.2,.8,.2,1)' });
}
```

这里假设水平、无缩放的定位容器，指示条 `position:absolute`，初始宽度为零。首次定位、字体加载和容器变化时传 `duration=0` 重新定位；多行标签改用每项自身的选中线。监听动态偏好变化时取消正在运行的非必要动画，卸载时清理监听、观察器、动画和计时器。

## 性能与打断测试

- 优先动画 `transform`、`opacity`，避免 `transition: all`、整屏滤镜、常驻 `will-change`、循环读写布局。拖动按帧合并更新；离屏或切到后台暂停持续渲染。长列表与大图在目标设备上检查掉帧和布局跳动。
- 业务完成、焦点恢复、可点击性不依赖 `animationend`。减少动态效果时关闭视差、自动轮播、缩放、位移和弹簧，JS、视频与 CSS 同步处理，保留文字和选中结果。
- 实测连续点击、半途关闭、切换后立即返回、网络乱序、断网重试、只用键盘和无 hover 设备。若动作结束后不知道改了什么，先修结果状态而非再调曲线。
