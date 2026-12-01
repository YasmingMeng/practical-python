agent_name:str = "  customer support agent  "
input_tokens:str = "1500"
output_tokens:int  = 800
input_price:float = 0.002
output_price:float = 0.008

print("========= Agent Usage Report =========")
#将 Agent 名称去除两端空格，并转换为标题式大小写。
print(f"Agent: {agent_name.strip().title()}")
#计算输入和输出 Token 总量。
print(f"Input Tokens: {int(input_tokens)}")
print(f"Output Tokens: {output_tokens}")
total_tokens:int = int(input_tokens) + output_tokens
print(f"Total Tokens: {total_tokens}")
#分别计算输入、输出费用，再计算总费用。
input_cost = int(input_tokens) * input_price /1000
output_cost = output_tokens * output_price / 1000
total_cost = input_cost + output_cost
print(f"Input Cost: {input_cost:.4f} RMB")
print(f"Output Cost: {output_cost:.4f} RMB")
print(f"Total Cost: {total_cost:.4f} RMB")
print("======================================")
