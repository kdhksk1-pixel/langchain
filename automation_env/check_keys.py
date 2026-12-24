"""점검 4: .env의 키 5개가 실제로 동작하는지 가볍게 호출해 본다"""
import os

import anthropic
import dart_fss as dart
import openai
import requests
from dotenv import load_dotenv
from huggingface_hub import auth_check, whoami

load_dotenv()
KEYS = ["ANTHROPIC_API_KEY", "OPENAI_API_KEY", "HF_TOKEN", "DATA_GO_KR_API_KEY", "DART_API_KEY"]
# 금융위원회 주식시세정보 API 주소(공공데이터포털)
STOCK_URL = "https://apis.data.go.kr/1160100/GetStockSecuritiesInfoService_V3/getStockPriceInfo_V3"


# 키 값은 화면에 앞 7글자만 보인다(캡처·로그 유출 방지)
def mask(value: str | None) -> str:
    return f"{value[:7]}..." if value else "없음"


# 점검 함수 하나를 실행하고 성공·실패를 한 줄로 출력한다.
def check(name: str, func) -> bool:
    try:
        print(f"  [OK] {name}: {func()}")
        return True
    except Exception as e:
        print(f"  [실패] {name}: {type(e).__name__}: {str(e)[:120]}")
        return False


# 요금이 들지 않는 호출(모델 목록, 계정 정보, 시세 1건)만 쓴다.
def claude() -> str:
    return f"모델 {len(list(anthropic.Anthropic().models.list()))}개 조회"


def gpt() -> str:
    return f"모델 {len(list(openai.OpenAI().models.list()))}개 조회"


def hugging_face() -> str:
    user = whoami()["name"]
    # 동의하지 않았으면 GatedRepoError가 난다
    auth_check("pyannote/speaker-diarization-community-1")
    return f"계정 {user}, pyannote 모델 이용 동의 확인"


def data_go_kr() -> str:
    params = {"serviceKey": requests.utils.unquote(os.environ["DATA_GO_KR_API_KEY"]),
              "resultType": "json", "likeSrtnCd": "005930", "numOfRows": 1}
    body = requests.get(STOCK_URL, params=params, timeout=10).json()["response"]["body"]
    items = body["items"]["item"]
    # 결과가 1건이면 목록이 아니라 딕셔너리 하나로 올 때가 있다.
    item = items[0] if isinstance(items, list) else items
    return f"{item['itmsNm']} {item['basDt']} 종가 {int(item['clpr']):,}원"


def opendart() -> str:
    # 진행 표시(스피너)를 끈다. 켜 두면 키 오류 때 프로그램이 끝나지 않는다.
    dart.enable_spinner(False)
    corp = dart.get_corp_list().find_by_corp_name("삼성전자", exactly=True)[0]
    return f"{corp.corp_name} 고유번호 {corp.corp_code}"


if __name__ == "__main__":
    print("키 확인(앞 7글자):")
    for key in KEYS:
        print(f"  {key} = {mask(os.getenv(key))}")
    print("호출 확인:")
    results = [check("Claude", claude), check("OpenAI", gpt), check("Hugging Face", hugging_face),
               check("공공데이터포털 주식시세", data_go_kr), check("OpenDART", opendart)]
    print(f"{sum(results)}/{len(results)}개 통과")