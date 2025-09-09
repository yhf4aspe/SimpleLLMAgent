from qwenagent.csvagent.csvagent import csv_agent

csv_path = "csv_data/Gas_price_profile.csv"
task = "price 列的均值是多少？"
result = csv_agent(csv_path, task)
print(result)

# csv_path = "csv_data/Escherichia_coli_BW25113_clean.csv"
# task = "请你使用机器学习方法预测转座子插入之后细胞的适应度。"

# # from qwenagent.biotools.machine_learning_functioncall import train_transposon_regression_model

# # train_transposon_regression_model(csv_path)

# from qwenagent.biotools.bioagent import bioagent

# result = bioagent(task)
# print(result)