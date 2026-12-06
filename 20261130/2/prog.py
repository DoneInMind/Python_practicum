import sys

data = sys.stdin.buffer.read()
s = data.decode('utf-8')
result = s.encode('latin1', errors='replace').decode('cp1251', errors='replace')
sys.stdout.buffer.write(result.encode('utf-8'))
