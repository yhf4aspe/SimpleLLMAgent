from qwenagent.response.qwen import get_response
from qwenagent.utils.executecode import execute_code
from qwenagent.utils.parse_output import parse_tag

prompt_csv_agent = """
## 背景
现在有一份 csv 文件需要你写一段代码去分析其中的数据
## 任务
[MASK:task]
## 输入
csv 文件的目录 [MASK:csv_file_path]
## 格式
<think>
你的简要思考过程
</think>
<code>
``` python
def analyze_csv(csv_file_path: str):
    # 读取 csv 文件
    df = pd.read_csv(csv_file_path)
    # 进行数据分析
    ...
    return result
print(analyze_csv(...))
```
</code>
## 你的回复
"""

def csv_agent(csv_file_path: str, task: str):
    prompt = prompt_csv_agent.replace("[MASK:csv_file_path]", csv_file_path).replace("[MASK:task]", task)
    response = get_response(prompt, model="qwen-turbo", temperature=0)
    # print(response)
    code = parse_tag(response, 'code')
    return execute_code(code)