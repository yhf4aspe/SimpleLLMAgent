from setuptools import setup, find_packages

setup(
    name="qwenagent",
    version="3",
    packages=find_packages(),
    package_data={
        'qwenagent': ['*.jsonl', '*.csv'],  # 包含数据文件
    },
)