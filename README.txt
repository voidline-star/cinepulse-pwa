影脉 CinePulse    /    V9   Web Beta 1.5.2（PWA）
胡闹团队    第二十届全国大学生软件创新大赛    AI + 影像

01   启动
将整个 ZIP 解压到可写文件夹，在 Windows 桌面版 Edge 双击打开 index.html。保留旁边的 vendor 文件夹。无需服务端、账号、网络、API 密钥或命令行。已在 Edge 159.0.4402.78 上验证。
手机上使用请见 06 节（PWA 安装）；也可在解压目录运行 `python start-pwa.py` 后用本机 http://localhost:8080/ 预览。
首页内置的四格渡轮图为 AI 示例。若要只用自己的素材，请先点页底“清空项目”。选中照片或带声视频时注意人物隐私、版权和地点信息，AI 生成或明显改编的素材需在“编辑”里勾选。

02   两分钟体验《等我》
① 默认已选码头和夜景。改为“城市入夜”，点“分析意图”，建议补细节。再试“和朋友一起坐渡轮”，建议变为互动。文本判断不明确时会保留当前主题，也可手选。
② 点“从相册找回”，加入“朋友登船”。搜索“船票”，加入“蓝色船票”。示例中“朋友一起看日落”是用户预设的文字线索，不能证明画面里的人物身份。
③ 进入故事板，比较朋友同行和城市漫游的首镜。回到朋友同行，把首镜字幕改成“你走了两步，又停下来等我”。点首镜的“过渡”，填“过了江，就是傍晚”，保留 2 秒，应用后总长 14 秒。切到城市版，手记隐藏，片长变 12 秒。切回朋友版，手记恢复。可单独移除。
④ 选“江面微光”“晚渡”或“无声”，预览并核对字幕、授权、隐私与 AI 标记。勾选后可以分别下载分镜清单和短片。示例清单见 StoryProject.json。标签、文件路径、拍摄日期和视觉向量不会写入清单。字幕及手记会随清单分享。
⑤ 输出 1280 × 720 WebM，按 16∶9 居中裁切。默认使用程序合成配乐，原片音轨不混入，未做真人对白混音。导出是实时录制，需保持标签页在前台。展示 MP4 的解说为后期合成。

03   三个独立检查
按图找图   点击“恢复示例”，再一次导入 samples 中的三张 JPG。进入相册，将起止日期设为 2022-08-17 和 2023-07-16 并点“查找”，应恰好留下两张。点江面照片的“找相似”，程序从全池重新比较，排除参考图，按 256 维向量余弦相似度排序。首项为“江上夜色”，约 0.797。分值只衡量画面相近程度。可再加文字和日期，点“重置筛选”退出。日期只从文件名或手工输入取得，日期未知时不进入限期结果。文件名没有角色线索的素材标为待分类，不会提前填满缺镜清单。
同行校时   依次选 samples/a.webm 和 b.webm，点击“计算时差”。示例中 B 的同一声音晚 120 毫秒。亦可使用两段有共同声音的授权录音或带声视频，各不超过 32 MiB。浏览器需能解码音轨。取第一声道开头至多 10 秒，少于 3 秒拒绝，在 ±500 毫秒内估计。正值说明 B 更晚，负值相反。噪声、回声或真实偏移越界可能误导结果，需人工复查。不会自动调整时间轴。
本机草稿   在私人设备点页底“保存草稿”。本浏览器只留一份，确认后覆盖上次草稿。刷新后打开原地址再点“恢复草稿”，重新核对才可下载。“清空项目”只清当前会话。“删除草稿”清除已存数据，当前编辑仍在。无痕模式、清站点数据、移动文件或空间不足都可能导致草稿不可用，应另行保管原片。草稿含所有导入文件，分镜清单不能恢复工程。

04   限制
每工程最多 24 条，单文件 120 MiB 以内。短片每条选择一个 0.25—6 秒片段。大图和高码率视频建议小批导入。视频只分析代表帧，三点采样未必选中关键动作。切换主题或重新选片会重排。未接入 Android 相机、跨设备传片、语音转写、生成式视频过渡或云发布。实拍照片来自公开授权素材，详见 SOURCES.txt。用户调研与团队双机外拍尚待进行。

05   代码与复核
src/engine.js     60 条训练短句、朴素贝叶斯、文本排序、日期和序列校验
src/app.js        三页交互、文件接入、代表帧采样、字幕与角色
src/library.js    本地 MobileNet 特征与 IndexedDB 草稿
src/sync.js       双轨 GCC-PHAT 偏移、旁峰筛查与测试信号
src/studio.js     手记、调序、预演、清单与录制
src/score.js      双音色分解和弦与 Web Audio 音轨
src/page.html     页面骨架和样式
manifest.webmanifest  PWA 名称、图标与全屏启动声明
sw.js             Service Worker，预缓存页面与图标，离线可用
icons/            PWA 图标（SVG / 192 / 512 / maskable / apple-touch-icon）
start-pwa.py      本地 PWA 预览服务（Python 标准库）
verify-pwa.mjs    PWA 自检（无头 Edge + CDP 验证 manifest、SW、图标）
vendor/           TF.js、预训练权重及许可。详见 SOURCES.txt
schema.sql        未来移动端的独立 SQLite 契约，未接入浏览器

以下命令仅供研发验证，在解压目录运行。Python 3 标准库足以构建和运行数据库测试。Node.js 24 可运行算法测试。acceptance.cjs、browser-test.cjs、ui-regression-v15.cjs 需另有 Playwright 及桌面 Edge，使用隔离浏览器和系统临时目录。package.json 仅提供开发用命令别名与浏览器脚本依赖声明，运行页面本身无需安装或联网。
python build.py
python schema_test.py
node test.cjs
node compare.cjs
node research.cjs
node extra.cjs
node regression-v15.cjs
node acceptance.cjs
node browser-test.cjs
node ui-regression-v15.cjs
node verify-pwa.mjs

结果见 metrics.txt、comparison.json、bench.json、extra.json、acceptance.json 和 StoryProject.json。research.cjs 读取随附 comparison.json。修改语料后先用 node compare.cjs 生成新的 UTF-8 JSON 并替换该文件再复跑。regression-v15.cjs 与 ui-regression-v15.cjs 只打印结果，不改写上述证据文件。测试均属开发验证，时间随机器负载变化。2026-12-26 本轮复测所用本机环境见 env.json（历史机器型号未记录在旧证据文件中）。

06   PWA 安装（手机）
PWA 必须通过 HTTPS 打开才能安装并离线缓存，直接双击 index.html（file://）或普通局域网 http 地址只能当网页用。
① 把本目录（index.html、sw.js、manifest.webmanifest、icons/、vendor/）部署到任意 HTTPS 静态托管，例如 GitHub Pages、Cloudflare Pages、Netlify。
② Android：用 Chrome 打开该 HTTPS 链接，点页面底部「安装 App」或浏览器菜单「安装应用 / 添加到主屏幕」。
③ iPhone / iPad：用 Safari 打开同一链接，点底部分享按钮 →「添加到主屏幕」；页面底部「安装 App」也会给出同样提示。
④ 安装后从主屏幕图标启动即为全屏独立窗口；首次成功加载后页面与图标已由 Service Worker 缓存，断网也可打开（导出短片、草稿仍只存在本机浏览器）。
⑤ 更新版本时同步提高 sw.js 的 CACHE_NAME（当前 cinepulse-pwa-v1.5.2），重新部署后用户联网打开一次即可自动换新。
