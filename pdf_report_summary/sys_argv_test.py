'''sys.argv 예제: 두 수를 입력받아 더하거나 곱한다.'''

'''
두가지 방식으로 실행
- uv run python sys_argv_test.py add 3 5 : 3 + 5
- uv run python sys_argv_test.py mul 3 5 : 3 * 5

- sys.argv = ['sys_argv_test.py', 'add', '3', '5']
'''

import sys

if len(sys.argv) !=4:
    print('사용법: python sys_argv_test.py < add|mul> <수1> <수2>')
    sys.exit(1)     # 강제 종료

# 아래 코드 4일 때만 실행
# add|mul 추출
op=sys.argv[1]

# 연산할 값을 추출
a=float(sys.argv[2])
b=float(sys.argv[3])

# 연산 결과 출력
if op=='add':
    print(f'{a} + {b} = {a+b}')
elif op=='mul':
    print(f'{a} * {b} = {a*b}')
else:
    print(f'지원하지 않는 연산입니다.{op}')
    print(op)