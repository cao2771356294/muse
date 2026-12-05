import { env, pipeline } from './vendor/transformers.min.js';

env.allowLocalModels = false;
env.backends.onnx.wasm.numThreads = 1;
env.backends.onnx.wasm.wasmPaths = new URL("./vendor/", import.meta.url).href;

let translator;
let activeModel;

self.onmessage = async ({ data: { text, chineseSource } }) => {
  const model = chineseSource ? 'Xenova/opus-mt-zh-en' : 'Xenova/opus-mt-en-zh';
  try {
    if (activeModel !== model) {
      if (translator) await translator.dispose();
      translator = null;
      activeModel = null;
      translator = await pipeline('translation', model, {
        device: 'wasm',
        dtype: 'q8',
        progress_callback: ({ status }) => {
          if (status === 'progress' || status === 'done') {
            self.postMessage({ status: 'loading' });
          }
        }
      });
      activeModel = model;
    }

    self.postMessage({ status: 'translating' });
    const [result] = await translator(text, { max_new_tokens: 512 });
    self.postMessage({ translation: result.translation_text });
  } catch (error) {
    console.error('Translation model failed', error);
    self.postMessage({ error: '本地模型加载或运行失败。请检查网络和浏览器可用内存，或在「模型」中切换到免费在线翻译。' });
  }
};
