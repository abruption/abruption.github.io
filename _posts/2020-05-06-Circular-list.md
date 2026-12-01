---
title: 원형리스트에서의 노드 삽입 알고리즘
author: abruption
date: 2020-05-06 15:06:00 +0900
categories: [Leature, Data Structure]
tags: [Circular List, Data Structure]
---

## 원형연결리스트에서 노드를 삽입하는 알고리즘

~~~cs
insertFirstNode(CL, x)
new ← getNode();
new.data ← x;
if (CL = null) then { // ① 
CL ← new; // ①-ⓐ
new.link ← new; // ①-ⓑ
}
temp ← CL; // ②
while (temp.link ≠ CL) do // ③ 
temp ← temp.link;
new.link ← temp.link; // ④
temp.link ← new; // ⑤
CL ← new; // ⑥
end insertFirstNode()
~~~
> 원형연결리스트에서 처음 노드로 삽입하는 알고리즘   

<br/>

- 원형 연결 리스트에서의 삽입연산은 거의 단순 연결 리스트와 동일하다.
- 마지막 노드의 링크를 첫 번째 노드로 연결하는 것만 단순 연결 리스트와 다르다.
- 리스트의 마지막에 노드를 삽입하는 것이 리스트의 처음에 노드를 삽입하는 것과 같다. 
- 따라서, 처음에 노드를 삽입하는 경우와 중간 노드로 삽입하는 경우로 나눌 수 있다.

<br/>

1. `if(CL = null)` : 공백 리스트인 경우 삽입하는 노드 `new`가 리스트의 첫 번째 노드이자 마지막 노드이다.
   - `CL ← new;` : `CL`에 새 노드 `new`를 저장한다. 이제 `new`가 리스트의 첫 노드다.
   - `new.link ← new;` : 빈 원형 리스트에는 노드가 하나뿐이라 첫 노드이자 마지막 노드다. 그래서 `new`의 링크도 자기 자신을 가리키게 한다.
2. `temp ← CL` : `temp`를 첫 노드인 `CL`에서 시작한다.
3. `while (temp.link ≠ CL) do temp <- temp.link;` : `temp.link`가 다시 `CL`을 가리킬 때까지 다음 노드로 이동한다. 멈췄을 때 `temp`가 마지막 노드다.
4. `new.link ← temp.link;` : 마지막 노드의 다음 노드는 첫 노드다. 그 링크를 `new.link`에 먼저 연결해 원형을 유지한다.
5. `temp.link ← new;` : 이제 기존 마지막 노드가 `new`를 가리키게 한다.
6. `CL ← new;` : 마지막으로 `CL`을 `new`로 바꿔 새 노드를 첫 노드로 둔다.
