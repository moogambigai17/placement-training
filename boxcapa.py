items = int(input())
cap = int(input())
boxes = items//cap
if items%cap != 0:
  ans +=1
print(ans)
