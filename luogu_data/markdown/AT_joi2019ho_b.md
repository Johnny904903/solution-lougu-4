# AT_joi2019ho_b 展覧会 (Exhibition)

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2019ho_b

## 题目描述

你打算举办一场画展。在展览会上，你需要将若干幅画装入画框，并从左到右依次排列展示。

有 $N$ 幅备选画作，编号为 $1$ 到 $N$。第 $i$ 幅画的尺寸为 $S_i$，价值为 $V_i$。

另外，有 $M$ 个画框，编号为 $1$ 到 $M$。第 $j$ 个画框的尺寸为 $C_j$。只有尺寸不超过 $C_j$ 的画作才能放入第 $j$ 个画框。每个画框最多只能放入一幅画。

所有展出的画作都必须装在某个画框中。为了美观，展出的画作必须满足以下条件：

- 对于任意相邻的两幅画，右侧画作所用画框的尺寸不小于左侧画作所用画框的尺寸。
- 对于任意相邻的两幅画，右侧画作的价值不小于左侧画作的价值。

你希望展出的画作数量尽可能多。

给定所有备选画作的数量、画框数量及它们的尺寸和价值，请编写程序求出最多能展出多少幅画作。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $M$  
> $S_1$ $V_1$  
> $\vdots$  
> $S_N$ $V_N$  
> $C_1$  
> $\vdots$  
> $C_M$

## 输出格式

请输出展览会上最多能展出的画作数量。

## 样例

### 样例输入 #1

```text
3 4
10 20
5 1
3 5
4
6
10
4
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
3 2
1 2
1 2
1 2
1
1
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
4 2
28 1
8 8
6 10
16 9
4
3
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
8 8
508917604 35617051
501958939 840246141
485338402 32896484
957730250 357542366
904165504 137209882
684085683 775621730
552953629 20004459
125090903 607302990
433255278
979756183
28423637
856448848
276518245
314201319
666094038
149542543
```

### 样例输出 #4

```text
3
```

## 提示

### 限制条件

- $1 \leq N \leq 100\,000$。
- $1 \leq M \leq 100\,000$。
- $1 \leq S_i \leq 1\,000\,000\,000$（$1 \leq i \leq N$）。
- $1 \leq V_i \leq 1\,000\,000\,000$（$1 \leq i \leq N$）。
- $1 \leq C_j \leq 1\,000\,000\,000$（$1 \leq j \leq M$）。

### 子任务

1. ($10$ 分) $N \leq 10$，$M \leq 10$。
2. ($40$ 分) $N \leq 1\,000$，$M \leq 1\,000$。
3. ($50$ 分) 无额外限制。

# 样例解释 1

在本输入输出样例中，可以依次排列（画作 $2$，画框 $2$）、（画作 $1$，画框 $3$），这样可以展出 $2$ 幅画作。无法展出 $3$ 幅或更多画作，因此输出 $2$。这里，（画作 $i$，画框 $j$）表示画作 $i$ 被装入画框 $j$。

# 样例解释 2

- - - - - -

# 样例解释 3

- - - - - -

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_joi2019ho_b 展覧会 (Exhibition)

- 作者：Gouryella（UID 198964）
- 发布时间：2024-08-27 16:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/eh8329bt

介绍一种构式还烧脑子的做法。

先将数据处理一下，将画框按大小排序，将画按美观度排序。

然后就可以通过二分，来判断一张画可以放在第几个画框及之后。

先无脑 dp，设 $f_{i,j}$ 为处理到了第 $i$ 张画，最后一张画放在第 $j$ 个画框里，此时放入的最大的画的个数，式子：

$$f_{i,\max(s_i,j+1)}=\max(f_{i-1,j+1},f_{i,\max(s_i,j+1)})$$

这样能拿一半的分数，观察做完 dp 时的数组，可以发现 $f_{i,j}-f_{i,j-1}\le 1$，这也意味着每次操作 dp 数组，实际上是去掉末尾，将 $[s_i+1,m-1]$ 这一块区域的元素加一，再在这个区间前插入一个元素。

于是可以用平衡树瞎瘠薄维护，并拿下[最慢解](/record/list?pid=AT_joi2019ho_b&orderBy=1&status=&page=2)。

哦对了排序别忘了美观度相等时按大小再拍一次不然爆零哈哈，，

码：

```cpp
#include<bits/stdc++.h>
using namespace std;
using ullong=unsigned long long;
const int MaxN=100005;
mt19937_64 rander(chrono::steady_clock::now().time_since_epoch().count());
int n,m;
struct Paint{
	int s,v;
}a[MaxN+1];
int b[MaxN+1];
struct Node{
	int val,max,tag,size;
	ullong heap;
	int lc,rc;
}tree[MaxN+1];
void PushDown(int u){
	if(tree[u].tag){
		if(tree[u].lc){
			tree[tree[u].lc].val+=tree[u].tag;
			tree[tree[u].lc].max+=tree[u].tag;
			tree[tree[u].lc].tag+=tree[u].tag;
		}
		if(tree[u].rc){
			tree[tree[u].rc].val+=tree[u].tag;
			tree[tree[u].rc].max+=tree[u].tag;
			tree[tree[u].rc].tag+=tree[u].tag;
		}
		tree[u].tag=0;
	}
}
void PushUp(int u){
	tree[u].max=tree[u].val;
	if(tree[u].lc)tree[u].max=max(tree[u].max,tree[tree[u].lc].max);
	if(tree[u].rc)tree[u].max=max(tree[u].max,tree[tree[u].rc].max);
	tree[u].size=1;
	if(tree[u].lc)tree[u].size+=tree[tree[u].lc].size;
	if(tree[u].rc)tree[u].size+=tree[tree[u].rc].size;
}
pair<int,int>Split(int u,int size){
	if(!u)return make_pair(0,0);
	PushDown(u);
	if(size<=tree[tree[u].lc].size){
		auto pi=Split(tree[u].lc,size);
		tree[u].lc=pi.second;
		PushUp(u);
		return make_pair(pi.first,u);
	}else{
		auto pi=Split(tree[u].rc,size-tree[tree[u].lc].size-1);
		tree[u].rc=pi.first;
		PushUp(u);
		return make_pair(u,pi.second);
	}
}
int Merge(int u,int v){
	if(!u||!v)return u+v;
	if(tree[u].heap<tree[v].heap){
		PushDown(u);
		tree[u].rc=Merge(tree[u].rc,v);
		PushUp(u);
		return u;
	}else{
		PushDown(v);
		tree[v].lc=Merge(u,tree[v].lc);
		PushUp(v);
		return v;
	}
}
void Solve(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i].s>>a[i].v;
	for(int i=1;i<=m;i++)cin>>b[i];
	sort(a+1,a+1+n,[](Paint a,Paint b){return a.v==b.v?a.s<b.s:a.v<b.v;});
	sort(b+1,b+1+m);
	for(int i=1;i<=n;i++)a[i].s=lower_bound(b+1,b+1+m,a[i].s)-b;
	int rt=0;
	for(int i=1;i<=m+1;i++){
		tree[i].size=1;
		tree[i].heap=rander();
		rt=Merge(rt,i);
	}
	for(int i=1;i<=n;i++){
		if(a[i].s>m)continue;
		auto pi1=Split(rt,a[i].s);
		auto pi2=Split(pi1.second,1);
		auto pi3=Split(pi2.second,m-a[i].s-1);
		int p1=pi1.first,p2=pi2.first,p3=pi3.first,p4=pi3.second;
		tree[p4].val=tree[p4].max=tree[p2].val+1;
		tree[p2].val=tree[p2].max=tree[p1].max+1;
		tree[p3].val++;
		tree[p3].tag++;
		tree[p3].max++;
		rt=Merge(p1,Merge(p2,Merge(p4,p3)));
	}
	cout<<tree[rt].max;
	
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	Solve();
	return 0;
}
```

---

### 题解 2：AT_joi2019ho_b 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2024-11-25 15:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/08kmde3r

贪心。

画框从大到小排序之后，从右往左填画，相当于是第 $i$ 幅画需要大小不超过 $c_i$，并且第 $i$ 幅画的美丽度不大于第 $i-1$ 幅的。

可以把画按照美丽度排序，美丽度相同，大小大的放在前面（前面大小限制宽松）。贪心放入，能放入就放入，不能放入就跳过。证明就是放了之后肯定不劣。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 1e6 + 5;
int n, m, b[N], t;
struct node{
    int a, b;
}a[N];
signed main(){
    // freopen("data.in", "r", stdin);
    // freopen("code.out", "w", stdout);
    scanf("%lld%lld", &n, &m);
    for(int i = 1; i <= n; i++){
        scanf("%lld%lld", &a[i].a, &a[i].b);
    }    
    for(int i = 1; i <= m; i++){
        scanf("%lld", &b[i]);
    }
    sort(a + 1, a + n + 1, [&](node x, node y){
        if(x.b != y.b) return x.b > y.b;
        return x.a > y.a;
    });
    sort(b + 1, b + m + 1, [&](int x, int y){
        return x > y;
    });
    for(int i = 1; i <= n && t < m; i++){
        if(a[i].a <= b[t + 1]){
            t++;
        }
    }
    printf("%lld\n", t);
    return 0;   
}
```

---

### 题解 3：题解：AT_joi2019ho_b 展覧会 (Exhibition)

- 作者：tXX_F（UID 402102）
- 发布时间：2024-03-15 16:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/35t139cc

#  AT_joi2019ho_b 展覧会 (Exhibition)

## 解题思路

由题意可知，最后展出的画，画框的大小和画的美观度都是单调不下降的。考虑倒序操作，选择当前画中美观值最大的且大小小于画框的画放入。如果画被放完了，那么直接输出答案并结束程序。

### 证明：

因为要使展出的画尽可能多，所以最后一幅画的美观度以及画框的大小要最大，之后的画的美观度即大小也要选剩下画中的最大者，这样才能保证选法最优。

## AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
char buf[1048576], *p1, *p2;
template<typename T>inline void Super_Quick_Read(T &x) {
	bool f = 1;
	x = 0;
	char ch = (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, 1 << 20, stdin), p1 == p2) ? 0 : *p1++);
	while (ch < '0' || ch > '9') {
		if (ch == '-') f = !f;
		ch = (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, 1 << 20, stdin), p1 == p2) ? 0 : *p1++);
	}
	while (ch >= '0' && ch <= '9')x = (x << 1) + (x << 3) + (ch ^ 48), ch = (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, 1 << 20, stdin), p1 == p2) ? 0 : *p1++);
	x = (f ? x : -x);
	return;
}
template<typename T>inline void Quick_Write(T x) {
	if (x < 0) putchar('-'), x = -x;
	if (x > 9) Quick_Write(x / 10);
	putchar(x % 10 + '0');
	return;
}
struct Project_Picture {
	int S, V;
} Pictures[100005];
int N, M, C[100005];
int Answer;
inline bool Compar(Project_Picture A, Project_Picture B) {
	if (A.V == B.V)return A.S > B.S;
	return A.V > B.V;
}
signed main() {
	Super_Quick_Read(N), Super_Quick_Read(M);
	for (register int i = 1; i <= N; ++i) Super_Quick_Read(Pictures[i].S), Super_Quick_Read(Pictures[i].V);
	for (register int i = 1; i <= M; ++i) Super_Quick_Read(C[i]);
	sort(Pictures + 1, Pictures + N + 1, Compar), sort(C + 1, C + M + 1);
	for (register int i = M, now = 1; i >= 0; i--) {
		while (now <= N && Pictures[now].S > C[i]) ++now;
		if (now > N) Quick_Write(Answer), exit(0);
		++now, ++Answer;
	}
	return 0;
}
```

---

### 题解 4：题解

- 作者：Evanth（UID 563250）
- 发布时间：2023-09-10 11:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jbkctsoq

## 翻译
有一个画展，其中有 $n$ 幅画，$m$ 个画框。

每幅画有一个大小 $s_i$ 和一个美观度 $v_i$。每个画框有一个大小 $c_j$。

一幅画能被装进一个画框，当且仅当画的大小不大于画框的大小。

考虑到美观因素，对于展出的任意两幅相邻的画要满足：
- 右边的画框大小不小于左边的画框；

- 右边的画的美观度不小于左边的画的美观度。

问最多能展出多少幅画。

## 分析
我们可以先考虑题目给出的限制条件。

很显然，要求满足的条件本质就是画的美观度以及画框的大小都是**单调不降**的。

于是我们先将画框按照从小到大排序。这样条件就解决了一个维度了。

我们可以模拟一个队列之类的东西，初始没有画框。

每次加入一个画框时，选出**当前 $s_i$ 小于等于这个画框且 $v_i$ 最小**的画，并且使用这个画框。当然如果没有符合条件的画那就 skip。

怎么实现呢？离散化之后树状数组之类的维护一下即可。

这样的贪心很显然是最优的，因为对于每次决策我们能发现，选择其它的画都是不优的。

---

### 题解 5：ATjoi2019hoB题解

- 作者：ethan0328（UID 310581）
- 发布时间：2023-09-10 10:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u0izim5k

## 题意

展览有 $n$ 幅画。每幅画有大小 $S_i$ 和美观度 $V_i$。

有 $m$ 个画框，每个画框的大小为 $C_i$。只有大小不超过 $C_i$ 的画才能放入画框 $i$ 中。

选出 $k$ 个画和画框，满足对于任意两幅相邻的画，画框大小单调不上升，画的美观度单调不上升。求 $k$ 的最大值。

## 思路

考虑一个贪心。最后选取的画框必为排序后最大的几个。考虑将画框排序，并依次放入画。

显然，先放美观度大的画，美观度相同时先放大小大的。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+10;
struct node
{
	int s,v;
	bool operator <(const node x) const
	{
		if(v==x.v)
		{
			return s>x.s;
		}else
		{
			return v>x.v;
		}
	}
};
int n,m,ans,c[N];
node a[N];
int main()
{
	int x;
	cin>>n>>m;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i].s>>a[i].v;
	}
	for(int i=1;i<=m;i++)
	{
		cin>>c[i];
	}
	sort(a+1,a+1+n);
	sort(c+1,c+1+m);
	x=1;
	for(int i=m;i;i--)
	{
		while(x<=n&&a[x].s>c[i])
		{
			x++;
		}
		if(x>n)
		{
			break;
		}
		x++;
		ans++;
	}
	cout<<ans;
}
```

---

