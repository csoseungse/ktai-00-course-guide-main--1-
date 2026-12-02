import json


def send_llm(json_text:str):
    """ json_text를 LLM에 보내고, 결과를 받는 예제입니다. """
    result = dict()
    result["respond"] = "오늘 날씨 좋아"
    result["token"] =10.2
    json_result = json.dumps(result, ensure_ascii=False)
    return json_result


def request(text:str):
    #text를 dict 로
    #dict 를 json 으로
    text_dict = dict()
    text_dict["question"] = text
    text_dict["quarter"] = 100
    text_dict["system"] = "친절한  선생님처럼 애기"

    json_text = json.dumps(text_dict, ensure_ascii=False)
    respond = send_llm(json_text)
    return respond

    


def app():
    """ 이것은 json test를 위한 예제입니다. """
    while True:
        cmd = input("명령을 입력하세요 (q: 종료): ")
        if cmd == "q":
            print("종료합니다.")
            break
        else:
            print(f"당신의 질문은: {cmd}")
            result =request(cmd)
            dict_result = json.loads(result)
            print(f"LLM의 응답은: {dict_result['respond']}")
            print(f"LLM의 토큰 소모량은: {dict_result['token']}")

if __name__ == "__main__":
    app()