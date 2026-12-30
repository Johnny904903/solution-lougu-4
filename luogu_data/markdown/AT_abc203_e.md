# AT_abc203_e [ABC203E] White Pawn

- 难度：提高+/省选−（difficulty=4）
- 标签：模拟
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc203_e

## 题目描述

设 $N$ 为正整数。有一个 $(2N+1)\times (2N+1)$ 的棋盘，行和列的编号分别为 $0$ 到 $2N$，位于第 $i$ 行第 $j$ 列的格子记作 $(i,j)$。

棋盘上有一个白色兵，最初放在 $(0,N)$。有 $M$ 个黑色兵，第 $i$ 个黑色兵放在 $(X_i, Y_i)$。

当白色兵在 $(i,j)$ 时，你可以通过以下任一操作移动白色兵：

- 若 $0\leq i\leq 2N-1$，$0\leq j\leq 2N$，且 $(i+1,j)$ 没有黑色兵，则可以将白色兵移动到 $(i+1,j)$。
- 若 $0\leq i\leq 2N-1$，$0\leq j\leq 2N-1$，且 $(i+1,j+1)$ 有黑色兵，则可以将白色兵移动到 $(i+1,j+1)$。
- 若 $0\leq i\leq 2N-1$，$1\leq j\leq 2N$，且 $(i+1,j-1)$ 有黑色兵，则可以将白色兵移动到 $(i+1,j-1)$。

黑色兵不能移动。

请你求出，经过若干次操作后，白色兵最终可以到达 $(2N,Y)$ 的不同 $Y$ 的个数。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$ $X_1$ $Y_1$ $:$ $X_M$ $Y_M$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 4
1 1
1 2
2 0
4 2
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
1 1
1 1
```

### 样例输出 #2

```text
0
```

## 提示

## 限制条件

- $1\leq N\leq 10^9$
- $0\leq M\leq 2\times 10^5$
- $1\leq X_i\leq 2N$
- $0\leq Y_i\leq 2N$
- $(X_i, Y_i)\neq (X_j, Y_j)$（$i\neq j$）
- 所有输入均为整数。

## 样例解释 1

可以分别如下移动到 $(4,0)$、$(4,1)$、$(4,2)$ 这三个位置：

- $(0,2)\to (1,1)\to (2,1)\to (3,1)\to (4,2)$
- $(0,2)\to (1,1)\to (2,1)\to (3,1)\to (4,1)$
- $(0,2)\to (1,1)\to (2,0)\to (3,0)\to (4,0)$

另一方面，无法移动到 $(4,3)$ 和 $(4,4)$。因此，输出 $3$。

## 样例解释 2

无法将白色兵从 $(0,1)$ 移动到其他位置。

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_abc203_e [ABC203E] White Pawn

- 作者：wNv_sakula（UID 997236）
- 发布时间：2025-01-05 12:50
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ref58umu

由于 $m \le 2 \times 10^{5}$，所以可以把有黑格子的行扔到一个 map 里面，然后再用一个 set 存储当前能走到哪些格子。按照题意暴力转移，开两个 vector in 和 out，分别存储哪些格子要删掉，哪些格子要加入。

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;

int main()
{
	int n,m;
	scanf("%d%d",&n,&m);
	map<int,vector<int>> Map;
	set<int> Set;
	for(int i=1;i<=m;i++)
	{
		int x,y;
		scanf("%d%d",&x,&y);
		Map[x].push_back(y);
	}
	Set.insert(n);
	for(auto i:Map)
	{
		vector<int> in,out;
		for(int j:i.second)
		{
			if(Set.count(j)) out.push_back(j);
			if(Set.count(j-1)||Set.count(j+1)) in.push_back(j);
		}
		for(int j:out) Set.erase(j);
		for(int j:in) Set.insert(j);
	}
	printf("%d",Set.size());
	return 0;
}
```

---

### 题解 2：题解：AT_abc203_e [ABC203E] White Pawn

- 作者：kanglr1013（UID 717265）
- 发布时间：2025-01-04 10:04
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/maun8i2g

随机跳题跳到的。  
## 题目大意  
有一个 $(2n + 1) \times (2n + 1)$ 的棋盘，有一个白棋在 $(0, n)$。  
当白棋在 $(i, j)$ 时你可以进行以下操作：  

1. 如果 $(i + 1, j)$ **没有**黑棋，你可以走到那。  
2. 如果 $(i + 1, j - 1)$ **有**黑棋，你可以走到那。  
2. 如果 $(i + 1, j + 1)$ **有**黑棋，你可以走到那。  

求到 $(2n + 1)$ 行时能够到达多少个点。  

$1 \le n \le 10^9,0 \le m \le 2 \times 10^5$ 
## 思路  
观察到 $1 \le n \le 10^9$，直接模拟肯定是不行的。  

根据题目，白棋所能够到达的位置只与黑棋有关联。  
如果一行没有任何一个黑棋，那么它的状态只能由上一行继承过来，即只能进行操作 1。  

黑棋至多有 $2 \times 10^5$ 个，故可以考虑只枚举每一个黑棋的位置。  
具体地，我们从小到大枚举每一行每一个黑棋的位置，然后按照题目中给定的操作进行分类讨论即可。  

在实现上，可以离散化或者使用 `map` 套 `vector` 存储每一行黑棋的位置，用 `set` 统计答案即可。  
最后 `set` 的大小即为答案，时间复杂度 $\mathcal{O}(m \log m)$。  

## 代码  
[My Submission](https://atcoder.jp/contests/abc203/submissions/61349975)

---

### 题解 3：题解：AT_abc203_e [ABC203E] White Pawn

- 作者：Louis_lxy（UID 1203411）
- 发布时间：2024-06-10 20:08
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/2eyial26

## 前言

其实个人觉得这题根本没有绿题的难度，就是一堆技巧优化模拟而已啊。

## 思路

用个 map 储存各层的黑子，然后用个 set 储存当前层能到达的位置，然后直接暴力转移到下一层即可，记得不能立马处理删除和添加，要到处理完整层再处理。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

int main()
{
	int n, m;
	map<int, vector<int>> a;
	scanf("%d %d", &n, &m);
	for (int i = 1, x, y; i <= m; ++i)
	{
		scanf("%d %d", &x, &y);
		a[x].push_back(y);
	}
	set<int> can;
	can.insert(n);
	for (auto i : a)
	{
		vector<int> pop, push;
		for (int j : i.second)
			if (can.count(j))
				pop.push_back(j);
		for (int j : i.second)
			if (can.count(j - 1) || can.count(j + 1))
				push.push_back(j);
		for (int j : pop) can.erase(j);
		for (int j : push) can.insert(j);
	}
	printf("%d", can.size());
	return 0;
}
```

---

### 题解 4：题解：AT_abc203_e [ABC203E] White Pawn

- 作者：amlhdsan（UID 576387）
- 发布时间：2025-12-12 21:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5gk12wlf

我们观察到有两种走的形式。

第一种，从一个格子开始「一路走到黑」，也就是一直往下走，直到碰到黑格子为止。

第二种，从一个格子跳转到左下或者右下有黑色格子的地方，然后重复第一或者第二种。

于是我们发现能到达的格子就是一列一列的「竖条」组成的。

由于 $N$ 的范围很大，而 $M$ 很小，于是会出现很多很多空着的行。在这些行中，我们只能做第一种，所以很容易想到按照从上到下的顺序进行排序，然后从上到下进行处理，每碰到一行有黑格子的，就对其进行处理。

具体的，我们对于一行，从左到右处理。处理当前列能够达到的块，如果该块下方为黑，则该块就必须被「清除」；如果该块下方为白，则保留；如果该块左下或者右下方有黑块，那么左下方右下方就可以「加一个」。

对于这种删除，加入，去重的问题，我们很容易想到使用 `set` 进行处理，时间复杂度 $\mathcal{O}(m\log m)$。

---

### 题解 5：题解：AT_abc203_e [ABC203E] White Pawn

- 作者：XhyHoles（UID 1909638）
- 发布时间：2025-10-09 23:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/omw3p04o

### Solution

注意到只有有黑棋子的行会对到达区间产生影响。于是我们容易想到离散化，这样之后行数和棋子数都是 $2 \times 10^5$ 级别的。

于是使用 STL map 来存储每一列是否能到达，类似于滚动数组的思想，每次对黑棋子的位置左右进行更新即可，总复杂度是 $O(m \log m)$。

### Code

```cpp
#include <bits/stdc++.h>
#define pre(i) (i - 1)
#define nxt(i) (i + 1)
using namespace std;

constexpr int M = 4e5;

int n, m, x[M], rx[M], cb[M], y[M];
int cnt, tmp[M], ans;
vector <int> pos[M];
map <int, bool> mp;

inline void assign(int p, bool val) {
	if (mp[p] && !val) --ans;
	else if (!mp[p] && val) ++ans;
	mp[p] = val;
	return ;
}

int main(void) {
	cin.tie(0) -> ios::sync_with_stdio(false);
	cin >> n >> m;
	for (int i = 1; i <= m; ++i)
		cin >> x[i] >> y[i], tmp[++cnt] = x[i];
	sort(tmp + 1, tmp + cnt + 1), cnt = unique(tmp + 1, tmp + cnt + 1) - (tmp + 1);
	for (int i = 1; i <= m; ++i)
		rx[i] = lower_bound(tmp + 1, tmp + cnt + 1, x[i]) - tmp, cb[rx[i]] = x[i], pos[rx[i]].push_back(y[i]);
	mp[n] = true, ++ans;
	for (int i = 1; i <= cnt; ++i) {
		if (!cb[i]) continue;
		vector <pair <int, bool>> vec; 
		for (int p : pos[i])
			if ((!p || !mp[pre(p)]) && (p == (n << 1 | 1) || !mp[nxt(p)])) vec.push_back(make_pair(p, false));
			else vec.push_back(make_pair(p, true));
		for (auto it : vec)
			assign(it.first, it.second);
	}
	cout << ans;
	return 0;
}
```

---

### 题解 6：AT_abc203_e  White Pawn 解题报告

- 作者：Kawaii_qiuw（UID 1126638）
- 发布时间：2025-05-17 18:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nh8h76k5

### 题意
有一个 $(2N+1)\times(2N+1)$ 的正方形棋盘，行数、列数下标都依次从 $0$ 到 $2N$。我们用 $(i,j)$ 表示棋盘上 $i$ 行 $j$ 列的位置。

我们有一颗棋子，初始位置在 $(0,N)$。棋盘上有 $M$ 个黑方格，第 $i$ 个的位置在 $(X_i,Y_i)$，其余都是白方格。

当棋子在 $(i,j)$ 时，你可以执行任意下列操作，但不能移出棋盘：

- $(i+1,j)$ 是白色时，移到 $(i+1,j)$；
- $(i+1,j-1)$ 是黑色时，移到 $(i+1,j-1)$。
- $(i+1,j+1)$ 是黑色时，移到 $(i+1,j+1)$。

棋盘上的方格不能移动。求棋盘的最后一行的能到达的列的个数。

### 思路

我们发现，当 $N$ 较大时，大多数行多是空着的，所以我们从每个 $X_i$ 开始考虑。对于白色的位置 $(i,j)$，如果不能到达 $(i-1,j)$，则不能到达 $(i,j)$。相反，对于黑色的 $(i,j)$，如果能到达 $(i-1,j-1)$ 或 $(i-1,j+1)$，则能到达 $(i,j)$。

因此，我们先排序每个 $(X_i,Y_i)$，再对于每个有黑色的行，用 ```set``` 维护能到达的列数，再按上述方法判断即可。

### 代码


```cpp
#include <bits/stdc++.h>
#pragma GCC optimize("Ofast")
using namespace std;

int main() {
	int n, m;
	scanf("%d%d", &n, &m);
	vector<pair<int, int> > black;
	black.reserve(m);
	while (m--) {
		int x, y;
		scanf("%d%d", &x, &y);
		black.emplace_back(x, y);
	}
	m = black.size();
	sort(black.begin(), black.end());
	set<int> cols;
	cols.insert(n);
	for (int l=0, r=0; l<m; l=r) {
		while (r < m && black[r].first == black[l].first) r ++;
		vector<int> rem, add;
		for (int i=l; i<r; i++) {
			int y = black[i].second;
			bool ok = cols.count(y - 1) || cols.count(y + 1);
			if (cols.count(y)) {
				if (!ok)
					rem.push_back(y);
			}
			else if (ok)
				add.push_back(y);
		}
		for (int y: rem) cols.erase(y);
		for (int y: add) cols.insert(y);
	}
	printf("%llu\n", cols.size());
	return 0;
}
```

完结撒花。

---

### 题解 7：题解：AT_abc203_e [ABC203E] White Pawn

- 作者：Pyrf_uqcat（UID 1137860）
- 发布时间：2025-03-08 21:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/skqjvhlo

题意：题意简洁明了，不多说了。

注意 $n\le10^9$，不可直接模拟。但是黑棋却不超过 $2\times10^5$ 个，因为 $x$ 和 $y$ 较大，所以用 map 存储黑棋信息。注意每层都有很多黑棋，用 set 套 vector 存储。

再用 set 存每层能到达哪些格子，暴力转移即可。


```cpp
#define max(a,b) (a)>(b)?(a):(b)
#define min(a,b) (a)<(b)?(a):(b)
#include <bits/stdc++.h>
#define int long long 

using namespace std;

int n,m;

map<int,vector<int>> mp;

set<int> s;

signed main()
{
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		int x,y;cin>>x>>y;
		mp[x].push_back(y);
	}
	s.insert(n);
	for(auto i:mp)
	{
		vector<int> era,ins;
		for(int j:i.second)
		{
			if(s.count(j)) era.push_back(j);
			if(s.count(j-1)||s.count(j+1)) ins.push_back(j);
		}
		for(int j:era) s.erase(j);
		for(int j:ins) s.insert(j);
	}
	int ans=s.size();
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 8：ABC203E解题报告

- 作者：Empty_Dream（UID 725951）
- 发布时间：2024-07-03 17:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vthp2ldf

## ABC203E 解题报告

### 分析

比较简单的一题。

对于暴力，很明显对于每一行每一个点判断是否能往下面转移，但是复杂度会炸。

但是我们发现黑点很少，而且白点的转移与黑点相关，我们就可以考虑只遍历每一个黑点，分两种情况讨论：

- 如果这个黑点的正上方有白点能到，那么上面那个白点会被阻拦。
- 如果左上或者右上有白点能到，那么就能转移到这个黑点上。

之后拿 `map` 套 `vector` 维护每一行黑点信息，`set` 表示初始点能到达的点的横坐标，然后对于每一行都进行上面的操作，最后答案就是 `set` 的大小。

注意：记得先记录下来两种情况的对应黑点的横坐标，再转移。

### 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 2e5 + 5;

int n, m;
int x[N], y[N];
map<int, vector<int>> mp;
set<int> st;

signed main(){
	cin >> n >> m;
	for (int i = 1; i <= m; i++) cin >> x[i] >> y[i], mp[x[i]].push_back(y[i]);//维护每一行的信息
	st.insert(n);//第一个点肯定能到
	for (auto it : mp){
		vector<int> v1, v2;
		for (int i = 0; i < it.second.size(); i++){
			if (st.count(it.second[i])) v1.push_back(it.second[i]);//会被阻拦的
		}
		for (int i = 0; i < it.second.size(); i++){
			if (st.count(it.second[i] - 1) || st.count(it.second[i] + 1)) v2.push_back(it.second[i]);//能转移过来的
		}
		for (int i = 0; i < v1.size(); i++) st.erase(v1[i]);
		for (int i = 0; i < v2.size(); i++) st.insert(v2[i]);//更新set
	}
	cout << st.size();
	return 0;
}
```

---

### 题解 9：题解：AT_abc203_e [ABC203E] White Pawn

- 作者：Kei__（UID 1032391）
- 发布时间：2024-12-29 19:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/emkn9edq

### 具体思路
如果直接模拟肯定会炸，因为 $N$ 的范围很大，因此还需进行离散化。在此并不推荐用 map，因为它的常数较大，而且本题以查询为主，因此更加推荐使用去重二分或哈希表。  
思路与其他题解差不多，枚举每行的黑子，统计该行同列的黑子和左上或左下的黑子后再统一进行转移。如果在统计过程中就进行转移会影响后续的统计，因此需全部统计完后再进行状态转移，也就是完成该行的删添。  
### 代码如下

```cpp
#include<bits/stdc++.h>
using namespace std;
//#define int long long
#define rep(i,a,b) for(int i=a;i<=b;i++)
#define deap(i,a,b) for(int i=a;i>=b;i--)
#define in(a) a=read()
const int N = 2e5+5;
const int inf = INT_MAX;
inline int read() {
	int x=0,f=1;
	char ch=getchar();
	while (ch<'0'||ch>'9') {
		if (ch=='-') f=-1;
		ch=getchar();
	}
	while (ch>='0'&&ch<='9') {
		x=x*10+ch-48;
		ch=getchar();
	}
	return x*f;
}
void fast() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
}
int n,m;
int a[N],b[N],c[N],top1,top2;
vector<int>sum[N];
set<int>s;//还是被迫用了红黑树           
signed main() {
	//fast();
	in(n),in(m);
	rep(i,1,m)in(a[i]),in(b[i]); 
	rep(i,1,m)c[i]=a[i];
	sort(c+1,c+m+1);
	int tot=unique(c+1,c+m+1)-c;//离散化   
	tot--;
	rep(i,1,m)sum[lower_bound(c+1,c+tot+1,a[i])-c].push_back(b[i]);//处理数据 
	s.insert(n);//初始化 
	rep(i,1,tot) {//枚举每行的黑子 
		top1=top2=0;//清空统计数组 
		for(auto v:sum[i]) {//记录同列的黑子和左上或左下的黑子 
			if(s.find(v)!=s.end())a[++top1]=v;//不浪费一点空间！ 
			if(s.find(v+1)!=s.end()||s.find(v-1)!=s.end())b[++top2]=v;
		}  
		rep(j,1,top1)s.erase(a[j]);//删添 
		rep(j,1,top2)s.insert(b[j]);
	}
	cout<<s.size();
	return 0;
}
```

---

### 题解 10：ABC203E

- 作者：panyanppyy（UID 262322）
- 发布时间：2022-11-05 07:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fek4qktm

校内 VP，赛时没看题，赛后发现是 EZ 题。

## Problem

一个 $(2n+1)\times(2n+1)$ 的棋盘上有 $m$ 个黑棋，你有一个白棋在 $(0,n)$。白棋在 $(i,j)$，每次可以对白棋进行一下操作：

1. 如果 $(i+1,j)$ **没有**黑棋，可以走到那。

2. 如果 $(i+1,j-1)$ **有**黑棋，可以走到那。
3. 如果 $(i+1,j+1)$ **有**黑棋，可以走到那。

问到 $2n+1$ 行时能走到多少个点。

$1\le n \le 10^9,0\le m\le 2\times10^5,0\le X_i,Y_i\le 2n$
## Solution

发现最后的答案对多只有 $n$。只有有黑色点的行有用，所以只要对每一个有用的行转移。可以直接用一个可以删数和加数的数据结构。

可以用 `set` 做到 $\mathcal O(m\log m)$ 的时间复杂度。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ri register
#define all(x) (x).begin(),(x).end()
#define se second
using namespace std;
template<typename T_>void operator+=(vector<T_>&x,const T_&y){x.push_back(y);}
template<typename T_>void operator+=(set<T_>&x,const T_&y){x.insert(y);}
template<typename T_>void operator-=(set<T_>&x,const T_&y){x.erase(y);}
map<int,vector<int>>a;
set<int>s;
int n,m;
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1,x,y;i<=m;i++)cin>>x>>y,a[x]+=y;
	s+=n;
	for(auto&i:a){
		vector<int>A,B;
		for(int j:i.se)
			if(s.count(j))A+=j;
		for(int j:i.se)
			if(s.count(j-1)||s.count(j+1))B+=j;
		for(int j:A)s-=j;
		for(int j:B)s+=j;
	}
	cout<<s.size()<<'\n';
	return 0;
}

```

---

