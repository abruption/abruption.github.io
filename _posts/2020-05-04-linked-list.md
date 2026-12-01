---
title: 연결리스트에서의 노드 삽입 알고리즘
author: abruption
date: 2020-05-04 00:56:00 +0900
categories: [Leature, Data Structure]
tags: [Linked List, Data Structure]
---

## 연결리스트에서 마지막 노드에 새로운 노드를 삽입하는 경우

~~~cs
insertLastNode(list, x)
	newnode ← getNode();
	newnode.data ← x;
	newnode.link ← null;
	//list가 null인 경우
	if (list = null) then {............①
		list ← newnode;
		return;
	}	                ............②
	temp ← list;              ..........②-ⓐ
	//list가 null이 아닌 경우
	while (temp.link ≠ null) do
	        temp ← temp.link;   ............②-ⓑ
	temp.link ← newnode;    ............②-ⓒ
end insertLastNode()
~~~
> 연결리스트에서 마지막 노드에 삽입하는 경우의 알고리즘   

<br/>

- 마지막 노드로 `newnode`를 삽입하기 위해 마지막 노드를 찾아야한다.
- 임시 참조변수 `temp`를 이용하여 리스트의 노드를 순회하여 마지막 노드를 찾는다.

<br/>

1. `if(list = null)` : `list`가 공백 리스트인 경우에 마지막 노드 삽입 연산은 중간노드로 삽입하는 과정과 같다
2. `list`가 공백이 아닌 경우
    - `temp←list` : 삽입할 자리를 찾으려면 먼저 리스트 끝까지 가야 한다. `temp`를 첫 노드로 잡고 링크를 따라가며 마지막 노드를 찾는다.
    - `while(temp.link ≠ null) do temp←temp.list` : `temp.link`가 null이 아니면 아직 다음 노드가 있다는 뜻이다. 반복할 때마다 `temp`를 다음 노드로 옮기고, 링크가 null인 노드에서 멈춘다.
    - `temp.link←newnode` : 마지막 노드의 링크에 새 노드 `newnode`를 연결한다. 이제 `newnode`가 리스트의 마지막 노드가 된다.
