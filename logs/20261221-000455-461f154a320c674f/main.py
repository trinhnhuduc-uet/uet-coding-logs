s = input().strip()
st = []
pairs = {')': '(', ']': '[', '}': '{'}
for c in s:
    if c in pairs:
        if not st or st.pop() != pairs[c]:
            print("NO")
            break
    else:
        st.append(c)
else:
    print("YES" if not st else "NO")