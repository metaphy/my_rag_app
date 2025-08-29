import requests

def process_text():
    # Ollama service
    url = "http://localhost:11434/api/generate"

    prompt = """对于下面给定的原始产品信息，格式化输出，不需要有包装材质，单位统一使用毫升，不允许出现升，L，ml等单位。
    前3条的输出如下：
    崂青可乐 750毫升
    崂青可乐 2500毫升
    崂青可乐 300毫升 * 50瓶/件
    ----------------------------------------------
    原始数据如下：
    崂青可乐玻璃瓶750mL
    崂青可乐塑料瓶2.5升
    一件50瓶每瓶300ml崂青可乐
    崂青可乐易拉罐330ml
    崂青可乐塑料瓶600毫升
    崂青可乐易拉罐275毫升
    每瓶355mL一箱6瓶崂青可乐玻璃瓶
    崂青可乐塑料瓶1.25L
    崂青可乐玻璃瓶1升
    崂青可乐易拉罐300ML装，一箱24听
    崂青可乐易拉罐350毫升
    一箱36瓶每瓶1升崂青可乐塑料瓶
    崂青可乐玻璃瓶1.5L
    一件12瓶每瓶500毫升崂青可乐塑料瓶装
    每罐250ML一件48罐崂青可乐易拉罐
    330毫升共24瓶一箱的崂青可乐
    """

    data = {
        "model": "gemma3:12b",  #deepseek-r1:8b
        "prompt": prompt,
        "stream": False 
    }

    response = requests.post(url, json=data)

    if response.status_code == 200:
        result = response.json()
        return result["response"]
    else:
        print("Response Error:", response.status_code)


def test_process_text():
    response = process_text()
    assert response is not None
    
    print(response)

    result = response.split("\n")
    assert result[0] == "崂青可乐 750毫升"
    assert result[1] == "崂青可乐 2500毫升"
    assert result[2] == "崂青可乐 300毫升 * 50瓶/件" 
    assert result[3] == "崂青可乐 330毫升"
    assert result[4] == "崂青可乐 600毫升"
    assert result[5] == "崂青可乐 275毫升"
    assert result[6] == "崂青可乐 355毫升 * 6瓶/箱"
    assert result[7] == "崂青可乐 1250毫升"
    assert result[8] == "崂青可乐 1000毫升"
    assert result[9] == "崂青可乐 300毫升 * 24听/箱"
    assert result[10] == "崂青可乐 350毫升"
    assert result[11] == "崂青可乐 1000毫升 * 36瓶/箱"
    assert result[12] == "崂青可乐 1500毫升"
    assert result[13] == "崂青可乐 500毫升 * 12瓶/件"
    assert result[14] == "崂青可乐 250毫升 * 48罐/件"
    assert result[15] == "崂青可乐 330毫升 * 24瓶/箱"

if __name__ == "__main__":
    test_process_text()