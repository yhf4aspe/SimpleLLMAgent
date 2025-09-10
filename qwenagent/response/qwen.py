import dashscope

lyn_api_key = 'xxx' # get api-key from qwen. https://help.aliyun.com/zh/model-studio/first-api-call-to-qwen?spm=a2c4g.11186623.help-menu-2400256.d_0_0_1.1ffd3e984Pfgqz&scm=20140722.H_2840915._.OR_help-T_cn~zh-V_1

model_qwen_max = 'qwen-max'

def get_response(prompt, model="qwen-plus", temperature=0.7, top_p=0.8):
    messages = [{'role': 'user', 'content': prompt}]

    response = dashscope.Generation.call(
        api_key=lyn_api_key,
        model=model,
        messages=messages,
        top_p=top_p,
        temperature=temperature,
        result_format='message',
        seed=377
    )
    try:
        return response.output.choices[0].message.content
    except:
        print(response)
        return "no reply"