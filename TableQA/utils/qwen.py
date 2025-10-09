from transformers import Qwen2_5_VLForConditionalGeneration, AutoTokenizer, AutoProcessor
from qwen_vl_utils import process_vision_info
import torch
import os

# 全局变量缓存模型，避免重复加载
_model = None
_processor = None
os.environ["CUDA_VISIBLE_DEVICES"] = "2"  # 设置使用的 GPU 设备

def load_model():
    """加载 Qwen-VL 模型和处理器"""
    global _model, _processor
    
    if _model is None or _processor is None:
        print("Loading Qwen-VL model...")
        
        model_path = "/home/lingjun/code/qwenvl/"  
        
        try:
            _processor = AutoProcessor.from_pretrained(model_path)
            
            _model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
                model_path,
                device_map="auto",
                torch_dtype=torch.bfloat16
            )
            
            print("Model loaded successfully!")
            
        except Exception as e:
            print(f"Failed to load model: {e}")
            return None, None
    
    return _model, _processor

def qwen_api(image_path: str) -> str:
    """使用本地 Qwen-VL 模型处理图像转 LaTeX"""
    global _model, _processor
    
    if not os.path.exists(image_path):
        return f"Error: Image file not found: {image_path}"
    
    # 直接使用全局变量，不再重复加载
    if _model is None or _processor is None:
        return "Error: Model not loaded. Please wait for startup to complete."
    
    try:
        messages = [
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "image": image_path,
                    },
                    {"type": "text", "text": "Convert this table to LaTeX format."},
                ],
            }
        ]

        text = _processor.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        image_inputs, video_inputs = process_vision_info(messages)
        inputs = _processor(
            text=[text],
            images=image_inputs,
            videos=video_inputs,
            padding=True,
            return_tensors="pt",
        )
        inputs = inputs.to("cuda")

        generated_ids = _model.generate(**inputs, max_new_tokens=8192)
        generated_ids_trimmed = [
            out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs.input_ids, generated_ids)
        ]
        output_text = _processor.batch_decode(
            generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False
        )
        
        return output_text[0] if output_text else "Error: No output generated"
        
    except Exception as e:
        print(f"Error in qwen_api: {e}")
        return r"""Error: Model inference failed. Please check the logs."""

def clear_model_cache():
    """清理模型缓存，释放内存"""
    global _model, _processor  
    if _model is not None:
        del _model
        _model = None
    if _processor is not None: 
        del _processor
        _processor = None
    
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    print("Model cache cleared")