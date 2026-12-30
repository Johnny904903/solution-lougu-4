# AT_codefestival_2015_qualB_d マスと駒と色塗り

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_codefestival_2015_qualB_d

## 题目描述

有 $10^{100}$ 个白色格子横向排列成一行。从左到右，第 $i$ 个格子称为格子 $i$。

此外，有 $N$ 个棋子，第 $i$ 个棋子称为棋子 $i$。

还有一个计数器，可以计数从 $0$ 到 $10^{100}$ 的数。

针对这些格子和棋子，要进行 $N$ 次操作。第 $i$ 次操作（$1 \leq i \leq N$）如下进行：

1. 首先，将棋子 $i$ 放在格子 $S_i$ 上，并将计数器初始化为 $0$。
2. 如果棋子所在的格子是白色，则将该格子涂黑，并将计数器加 $1$；如果棋子所在的格子是黑色，则将棋子移动到右边相邻的格子。
3. 重复步骤 $2$，直到计数器的值变为 $C_i$，此时操作结束。

请你求出所有操作结束后，每个棋子所在的格子的编号。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$  
> $S_1$ $C_1$  
> $S_2$ $C_2$  
> $\vdots$  
> $S_N$ $C_N$

- 第 $1$ 行给出整数 $N$，满足 $1 \leq N \leq 10^5$。
- 接下来的 $N$ 行，每行给出两个整数 $S_i$（$1 \leq S_i \leq 10^9$）、$C_i$（$1 \leq C_i \leq 10^9$），表示第 $i$ 次操作开始时将棋子 $i$ 放在格子 $S_i$，并在计数器达到 $C_i$ 时结束操作。

## 输出格式

输出共 $N$ 行。第 $i$ 行输出所有操作结束后棋子 $i$ 所在格子的编号。输出末尾需换行。

## 样例

### 样例输入 #1

```text
4
3 3
10 1
4 2
2 4
```

### 样例输出 #1

```text
5
10
7
11
```

### 样例输入 #2

```text
8
2 1
3 1
1 1
5 1
1 1
9 1
8 2
7 9
```

### 样例输出 #2

```text
2
3
1
5
4
9
10
18
```

### 样例输入 #3

```text
5
1000000000 1000000000
1000000000 1000000000
1000000000 1000000000
1000000000 1000000000
1000000000 1000000000
```

### 样例输出 #3

```text
1999999999
2999999999
3999999999
4999999999
5999999999
```

## 提示

## 部分分

本题设置了部分分。

- 若能正确解决所有操作结束后棋子所在格子的编号均不超过 $10^5$ 的数据集，则可获得 $35$ 分。
- 若能正确解决 $N \leq 1000$ 的数据集，则可额外获得 $40$ 分。
- 若能正确解决无额外限制的数据集，则可额外获得 $25$ 分。

## 样例解释 1

下图展示了每次操作后的格子和棋子的状态。  
![](http://code-festival-2015-qualb.contest.atcoder.jp/img/other/code_festival_2015_qualb/komasunuri.png)

## 样例解释 3

请注意，输出结果可能无法用 $32$ 位整数类型表示。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：AT_codefestival_2015_qualB_d マスと駒と色塗り 题解

- 作者：Meika_Mikoto（UID 954640）
- 发布时间：2024-09-09 21:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/uwux4e7m

# Preface
膜一下 [oyoham](https://www.luogu.com.cn/user/957618) 大佬和他介绍的题。
# Introduction

题面描述：

给你一个无限长的序列，初始全为 $0$，每次给你两个整数 $s,c$，将 $a_s$ 往后 $c$ 个非 $0$ 元素变为 $1$（包括 $a_s$）。对于每次操作，求最后一个被修改的位置的下标。

数据范围：

$1\le N \le 10^5,1\le S_i,C_i\le 10^9$。

本题有 [`set` 的做法](https://www.luogu.com/article/gexfgvx6)，本题解给出珂朵莉树的做法。

不会珂朵莉树的 [戳](https://www.luogu.com.cn/article/9hnol0ou)。

以下为本题珂朵莉树的核心代码：

```cpp
struct node{
	long long l,r;
	mutable long long val;
	node(int l,int r=0,int val=0):l(l),r(r),val(val){}
	friend bool operator<(node x,node y){
		return x.l<y.l;
	}
};
int n;
set<node> s;
set<node>::iterator split(int pos){
	set<node>::iterator it=s.lower_bound(node(pos));
	if(it!=s.end()&&it->l==pos){
		return it;
	}
	it--;
	if(it->r<pos){
		return s.end();
	}
	long long l=it->l;
	long long r=it->r;
	long long val=it->val;
	s.erase(it);
	s.insert(node(l,pos-1,val));
	return s.insert(node(pos,r,val)).first;
}
set<node>::iterator assign(set<node>::iterator ll,set<node>::iterator rr){
	int lx=ll->l,rx=rr->r,x=ll->val;
	s.erase(ll);s.erase(rr);
	return s.insert(node(lx,rx,x)).first;
}
```

本题设计维护连续颜色段的信息，我们使用 `node(l,r,op)` 来表示区间 $[l,r]$ 的颜色为 $0$ 或 $1$并考虑维护连续的颜色为 $1$ 的颜色段信息。

每次操作时 `insert(s,s+c-1)`。当有两段 $(x_1,y_1),(x_2,y_2)$ 且 $y_1 \ge x_2$，即两段有交集时，删去这两段后插入 $(x_1,y_2+y_1-x_2)$。

![](https://cdn.luogu.com.cn/upload/image_hosting/2y44mv52.png?x-oss-process=image/resize,m_lfit,h_1700,w_2250)

对于每个询问，插入新的元素后向左跳并合并跳到的合法区间即可。

```cpp
for(set<node>::iterator it=split(x);it!=s.end();++it){
			// 遍历 set 
			int l=it->l,r=it->r;
			if(!it->val){
				if(r-l+1<y){ // 变化的区间数量不足够，减去后继续遍历 
					y-=(r-l+1);it->val=1;
					while(it->l!=1){
						set<node>::iterator itl=it;it--;
						if(it->val==itl->val){
							it=assign(it,itl);
						}
						else{
							break;
						}
					}
				}
				else if(r-l+1==y){ // 找到结束点了 
					it->val=1;
					write(r);printf("\n");
					while(it->l!=1){
						set<node>::iterator itl=it;it--;
						if(it->val==itl->val){
							it=assign(it,itl);
						}
						else{
							break;
						}
					}
					break;
				}  
				else if(r-l+1>y){ // 当前区间节点个数多了 
					it=split(l+y);it--;
					it->val=1;
					write(it->r);printf("\n");
					while(it->l!=1){
						set<node>::iterator itl=it;it--;
						if(it->val==itl->val){
							it=assign(it,itl);
						}
						else{
							break;
						}
					}
					break;
				}
			}
		}
```

其中的

```cpp
while(it->l!=1){
  set<node>::iterator itl=it;it--;
  if(it->val==itl->val){
    it=assign(it,itl);
  }
  else{
    break;
  }
}
```

就是上面说的向左跳的过程。

# Code


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
inline int read(){
	int x=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9'){
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while(ch>='0'&&ch<='9') {
		x=x*10+ch-'0';
		ch=getchar();
	}
	return x*f;
}
inline void write(int x){
	if(x<0){
		putchar('-');
		x=-x;
	}
	if(x>9)
		write(x/10);
	putchar(x%10+'0');
	return;
}
struct node{
	long long l,r;
	mutable long long val;
	node(int l,int r=0,int val=0):l(l),r(r),val(val){}
	friend bool operator<(node x,node y){
		return x.l<y.l;
	}
};
int n;
set<node> s;
set<node>::iterator split(int pos){
	set<node>::iterator it=s.lower_bound(node(pos));
	if(it!=s.end()&&it->l==pos){
		return it;
	}
	it--;
	if(it->r<pos){
		return s.end();
	}
	long long l=it->l;
	long long r=it->r;
	long long val=it->val;
	s.erase(it);
	s.insert(node(l,pos-1,val));
	return s.insert(node(pos,r,val)).first;
}
set<node>::iterator assign(set<node>::iterator ll,set<node>::iterator rr){
	int lx=ll->l,rx=rr->r,x=ll->val;
	s.erase(ll);s.erase(rr);
	return s.insert(node(lx,rx,x)).first;
}
signed main(){
	n=read();
	s.insert(node(1,1e18,0));
	for(int i=1;i<=n;i++){
		int x=read(),y=read();
		for(set<node>::iterator it=split(x);it!=s.end();++it){ 
			int l=it->l,r=it->r;
			if(!it->val){
				if(r-l+1<y){ 
					y-=(r-l+1);it->val=1;
					while(it->l!=1){
						set<node>::iterator itl=it;it--;
						if(it->val==itl->val){
							it=assign(it,itl);
						}
						else{
							break;
						}
					}
				}
				else if(r-l+1==y){
					it->val=1;
					write(r);printf("\n");
					while(it->l!=1){
						set<node>::iterator itl=it;it--;
						if(it->val==itl->val){
							it=assign(it,itl);
						}
						else{
							break;
						}
					}
					break;
				}  
				else if(r-l+1>y){ 
					it=split(l+y);it--;
					it->val=1;
					write(it->r);printf("\n");
					while(it->l!=1){
						set<node>::iterator itl=it;it--;
						if(it->val==itl->val){
							it=assign(it,itl);
						}
						else{
							break;
						}
					}
					break;
				}
			}
		}
	}
	return 0;
}
```

---

### 题解 2：题解：AT_codefestival_2015_qualB_d マスと駒と色塗り

- 作者：oyoham（UID 957618）
- 发布时间：2024-09-02 17:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gexfgvx6

### Problem
给你一个无限长的序列，初始全为 $0$，每次给你 $s,c$，将 $a_s$ 往后 $c$ 个非 $0$ 元素变为 $1$（包括 $a_s$）。对于每次操作，求最后一个被修改的位置的下标。
### Solution
考虑将序列中为 $1$ 的极长连续段存储在集合 $S$ 中，每次操作时，起一段 $(s,s+c-1)$ 插进集合中，然后合并，具体的，若存在两个不同的段 $(x_a,y_a),(x_b,y_b)$ 属于 $S$ 且 $y_a\ge x_b$，则删去这两段并插入 $(x_a,y_b+y_a-x_b)$。  
注意到，只有新插入的元素能与其相邻元素合并，且合并后的元素不能与其左端点更小的元素合并，于是插入该元素后，先考虑能否与其左端点小于等于 $s$ 的第一个元素合并，再一直考虑能否向右合并。  
注意边界情况。由于总共插入 $n$ 段，每两段合成一段时段数减一，最多合并 $n-1$ 次，插入时二分每次 $\Theta(\log n)$，总时间复杂度为 $\Theta(n\log n)$。
### Code
代码中集合采用 set 实现。
```
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define int ll
inline ll read(){
	ll x=0;
	short f=1;
	char c=getchar();
	while(c>57||c<48){
		if(c==45) f=-1;
		c=getchar();
	}
	while(c<58&&c>47){
		x=(x<<1)+(x<<3)+(c^48);
		c=getchar();
	}
	return x*f;
}
inline void write(ll x){
	if(x<0ll) putchar(45),x=~x+1;
	if(x>9ll) write(x/10);
	putchar(x%10|48);
}
#define pint pair<int,int>
#define f first
#define s second
set<pint>S;//这里的pair<F,S>代表元素(F,F+S-1),
#define it set<pint>::iterator
int n=read();
signed main(){
	S.insert(make_pair(114514919810114514,1));
	S.insert(make_pair(-114514919810114514,1));//插入哨兵防止越界
	for(int i=1;i<=n;i++){
		int s=read(),c=read();
		pint x=make_pair(s,c);
		it I=S.lower_bound(make_pair(s,1145141919180));
		I--;
		if(I->f+I->s-1>=s){//能否向左合并
			x=*I;
			x.s+=c;
			it P=I;
			I++;
			S.erase(P);
		}
		else I++;
		//find first place behind s
		while(I->f-x.f<x.s){//能否向右合并
    //注意这里如果有(l,x)与(x+1,r)是不能合并的，最后一个修改的方格是x，所以写小于号。
			x.s+=I->s;
			it P=I;
			I++;
			S.erase(P);
		}	
		S.insert(x);//插入最后合成的元素
		write(x.f+x.s-1);putchar(10);//输出右端点
	}
}
```

---

