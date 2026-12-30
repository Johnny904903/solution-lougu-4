# AT_arc162_c [ARC162C] Mex Game on Tree

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 博弈论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc162_c

## 题目描述

给定一棵有 $N$ 个顶点的有根树，顶点编号为 $1$ 到 $N$。顶点 $1$ 是根，对于每个 $i\ (2\leq i \leq N)$，顶点 $i$ 的父节点为 $P_i$。

树上的部分顶点上写有 $0$ 到 $N$ 之间的整数。这些信息由数列 $A=(A_1,A_2,\ldots,A_N)$ 给出，若 $A_i\neq -1$，则表示顶点 $i$ 上写有整数 $A_i$；若 $A_i=-1$，则表示顶点 $i$ 上没有写整数。

Alice 和 Bob 进行游戏。Alice 先手，双方轮流操作，直到所有顶点都被写上整数。每次操作可以选择一个尚未写整数的顶点，并在其上写一个 $0$ 到 $N$ 之间的整数。

操作结束后，对于每个顶点 $v$，定义 $f(v)$ 为“在顶点 $v$ 的子树中（包括 $v$ 本身），没有被写下的最小非负整数”。

若存在某个顶点 $v$ 满足 $f(v)=K$，则 Alice 获胜，否则 Bob 获胜。请判断在双方都采取最优策略的情况下，谁会获胜。

有 $T$ 组测试数据，请分别作答。

## 输入格式

输入按以下格式从标准输入读入。

> $T$  
> $\mathrm{case}_1$  
> $\vdots$  
> $\mathrm{case}_T$

每组数据格式如下：

> $N\ K$  
> $P_2\ P_3\ \ldots\ P_N$  
> $A_1\ A_2\ \ldots\ A_N$

## 输出格式

输出 $T$ 行。对于第 $i$ 组测试数据，若 Alice 获胜则输出 `Alice`，否则输出 `Bob`。

## 样例

### 样例输入 #1

```text
2
4 2
1 1 2
-1 -1 3 1
6 4
1 2 2 1 3
-1 -1 -1 -1 -1 -1
```

### 样例输出 #1

```text
Alice
Bob
```

## 提示

## 限制

- $1\leq T\leq 10^3$
- $2\leq N\leq 10^3$
- $0\leq K\leq N$
- $1\leq P_i < i\ (2\leq i\leq N)$
- $-1\leq A_i\leq N\ (1\leq i\leq N)$
- 所有输入的数均为整数
- 所有测试数据中 $N$ 的总和不超过 $2\times 10^3$

## 样例解释 1

对于第 $1$ 组测试数据，Alice 可以在顶点 $2$ 上写 $0$，无论 Bob 如何操作，都有 $f(2)=2$，因此 Alice 获胜。对于第 $2$ 组测试数据，Bob 可以通过合理选择写入的整数，使得不存在 $f(v)=4$ 的顶点，因此 Bob 获胜。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：AT_arc162_c [ARC162C] Mex Game on Tree 题解

- 作者：_•́へ•́╬_（UID 90693）
- 发布时间：2023-06-22 13:11
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/5eubs6nw

## 思路

如果存在一个子树已经被填满，且 $\operatorname{mex}$ 已经是 $K$，那么 Alice 胜。

如果存在一个子树只剩一个空位，且存在一个数，填了之后 $\operatorname{mex}$ 为 $K$，那么 Alice 胜。

其他情况都是 Bob 胜。

如果你不能理解上面的判定为啥是对的，我可以再给你一个结论：Bob 填的所有数都一定恰好为 $K$。这样可以对【$\operatorname{mex}$ 为 $K$】这个判定条件进行最大程度的破坏。

所以，如果有两个空位，那就肯定破坏掉了。

## code

```cpp
#include<stdio.h>
#include<bitset>
#define N 1009
using namespace std;
inline char nc()
{
	static char buf[99999],*l,*r;
	return l==r&&(r=(l=buf)+fread(buf,1,99999,stdin),l==r)?EOF:*l++;
}
inline void read(int&x)
{
	bool t=0;char c=nc();for(;c<'0'||'9'<c;t|=c=='-',c=nc());
	for(x=0;'0'<=c&&c<='9';x=(x<<3)+(x<<1)+(c^48),c=nc());if(t)x=-x;
}
int t,n,m,f[N],x[N],cnt[N];bitset<N>a[N];
struct __readt__{inline __readt__(){read(t);}}_readt___;
main()
{
	read(n);read(m);for(int i=1;i<n;++i)read(f[i]),--f[i];
	for(int i=0;i<n;read(x[i++]));
	for(int i=0;i<n;cnt[i]=0,a[i++].set());
	for(int i=n-1;i>=0;--i)
	{
		if(~x[i])a[i][x[i]]=0;
		else++cnt[i];
		if(!cnt[i])if(a[i]._Find_first()==m){printf("Alice\n");goto nxt;}
		if(cnt[i]==1)if(a[i]._Find_first()==m||
			a[i]._Find_next(a[i]._Find_first())==m){printf("Alice\n");goto nxt;}
		if(i)a[f[i]]&=a[i],cnt[f[i]]+=cnt[i];
	}
	printf("Bob\n");
	nxt:if(--t)main();
}
```

---

### 题解 2：ARC162C 题解

- 作者：Lucky_Xiang（UID 120742）
- 发布时间：2023-06-23 10:29
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/brppoygt

# 题目

[ARC162C](https://www.luogu.com.cn/problem/AT_arc162_c)

# 思路

我们考虑 Alice 会在哪一个子树上获胜。 获胜子树必须满足以下条件：

1. 子树中的数字没有 $k$。
2. 子树中空结点的数量不少于缺少的数字的数量。
3. 在 Alice 填完所有空结点之前，Bob 不会来捣乱。

定义“可能的获胜子树”为满足 1、2 号条件的子树。

只要 Bob 在一个节点填入 $k$，从这个节点到根的所有节点都不能成为获胜子树的根节点。这样他可以同时破坏多个可能的获胜子树，我们考虑把这种情况化简。

假如 $u$ 和 $v$ 所代表的子树都是可能的获胜子树，而 $v$ 在 $u$ 的子树中。那么，只要 Bob 破坏了 $v$ 就能破坏 $u$，因此 Alice 肯定会放弃 $u$ 而保住 $v$。这样就缩小了可能的获胜子树的范围，使他们的子树互不相交。

因此，原问题被转化为了以下问题：给定若干个非负整数，Alice 可以把一个数字减一，Bob 可以删除一个数，两人轮流操作，Alice 先手，只要任何一个数变成了 $0$ 则 Alice 获胜，否则 Bob 获胜。

其中，每个“数”对应每个可能的获胜子树中空结点的个数。

可以分情况讨论：

- 若所有数中存在 $0$ 或 $1$，则 Alice 获胜。
- 若所有数中不存在 $0$ 或 $1$，只要 Alice 减小哪个数，Bob 就删除哪个数，因此 Bob 获胜。

因此，我们只需判断是否存在可能的获胜子树只有不超过一个空结点即可。因为 $N$ 只有 $10^3$，我们可以暴力枚举每个子树的信息，复杂度 $O(N^2)$。如果这题升级为 $N\le10^5$，那就可以考虑用 dsu on tree 维护，复杂度 $O(N \log N)$。

# 代码

[Code](https://atcoder.jp/contests/arc162/submissions/42837792)

---

### 题解 3：题解：AT_arc162_c [ARC162C] Mex Game on Tree

- 作者：lzx0921（UID 1592513）
- 发布时间：2026-06-13 07:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5hun4za6

[题目](https://www.luogu.com.cn/problem/AT_arc162_c)

考虑 Bob 会怎么写，发现 Bob 一定会写上 $k$，这样 $\operatorname{mex}$ 就一定不可能达到 $k$。

也就是说 Alice 只有一次机会，不然就会被 Bob 破坏掉。

那么可以得出结论，要么是当前子树没有 $-1$ 且 $\operatorname{mex}$ 达到 $k$，要么是当前子树只有一个 $-1$ 且只需一步就能使 $\operatorname{mex}$ 达到 $k$。

最后用 bitset 维护一下时间复杂度 $O(\frac{N^2}{w})$。

[code](https://atcoder.jp/contests/arc162/submissions/76603836)

---

### 题解 4：AT_arc162_c [ARC162C] Mex Game on Tree 题解

- 作者：Mindulle（UID 940009）
- 发布时间：2026-06-02 15:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/302khsel

如果 Bob 在一个节点上填了 $K$，那么 $\operatorname{mex}$ 就不可能为 $K$ 了。所以，当一个节点 $u$ 的子树内，有超过一个点没有填数，Bob 就可以在这些点中选择一个填 $K$。所以 Alice 获胜的可能只有两种：
1. $u$ 的子树的 $\operatorname{mex}$ 为 $K$。
2. 有一个节点没有填数，Alice 填了后可以使得子树的 $\operatorname{mex}$ 为 $K$。

考虑第二种情况怎么判断。要使得 $\operatorname{mex}$ 为 $K$，必须要使 $[0,K-1]$ 中的整数均出现过。所以，只要这些数中有且仅有一个未出现，Alice 就可以填这个数，从而使 $\operatorname{mex}$ 为 $K$。但需要注意的是，$K$ 不能出现。

DFS 计算 $\operatorname{mex}$ 即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e3+5;
// siz 表示 u 子树内未填数的个数
int T,n,k,p[N],a[N],siz[N];
bitset<N>vis[N]; // 表示节点 u 的子树中 i 是否出现过
bool f;
vector<int>g[N];
void dfs(int u,int fa){
    vis[u].reset(),siz[u]=(a[u]==-1);
    if(~a[u]) vis[u].set(a[u]);
    for(auto v:g[u]){
        if(v==fa) continue;
        dfs(v,u);
        siz[u]+=siz[v],vis[u]|=vis[v];
    }
    if(siz[u]<=1){
        int mex=0,cnt=0;
        mex=(~vis[u])._Find_first(); // 取反后第一个 1 即为 mex
        if(mex>n+1) mex=n+1;
        if(k>0){
            bitset<N>mask;
            for(int i=0;i<k;i++) mask.set(i);
            cnt=(k-(vis[u]&mask).count()); 
        }
        if(mex==k||(siz[u]==1&&cnt==1&&!vis[u].test(k))){f=1; return;}
    }
}
int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>T;
    while(T--){
        cin>>n>>k;
        for(int i=1;i<=n;i++) g[i].clear();
        for(int i=2;i<=n;i++){
            cin>>p[i];
            g[p[i]].push_back(i);
        }
        for(int i=1;i<=n;i++) cin>>a[i];
        f=0;
        dfs(1,0);
        cout<<(f?"Alice\n":"Bob\n");
    }
    return 0;
}
```

---

### 题解 5：题解：AT_arc162_c [ARC162C] Mex Game on Tree

- 作者：chrispang（UID 786127）
- 发布时间：2026-08-13 22:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5t2u9kmb

由于 Bob 一定会填 $K$，这样这个元素的所属子树的 $\operatorname{mex}$ 值一定不会到达 $K$。

1. 如果存在一棵子树存在至少两个结点的权值为 $-1$，则 Alice 无法通过操作这棵子树获胜，因为 Bob 拥有操作空间。

2. 如果存在一棵子树只有一个结点权值为 $-1$，而且只需要走一步就可以达到 $K$，那么 Alice 获胜。

3. 如果存在一棵子树没有结点权值为 $-1$，而且子树 $\operatorname{mex}$ 值为 $K$，那么 Alice 获胜。

若不满足上述 2 / 3 情况，则 Bob 获胜。

$\operatorname{mex}$ 值用 bitset 维护。

[Code](https://atcoder.jp/contests/arc162/submissions/76797268)

---

### 题解 6：AT_arc162_c [ARC162C] Mex Game on Tree 题解

- 作者：Safari小莫（UID 820807）
- 发布时间：2023-10-14 17:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i7yx12uq

[Luogu Link](https://www.luogu.com.cn/problem/AT_arc162_c)

考虑 Bob 的最优策略。

先说结论：Bob 一定会不断填 $k$。

证明：

- 如果 Bob 填的数字 $<k$ 则对 Alice 填的数没有影响甚至更优。
- 如果 Bob 填的数字 $>k$ 则对 Alice 填的数没有影响。
- 如果 Bob 填的数字 $=k$ 则 Alice 填任何数也无法将该树的父节点的 $\operatorname{mex}$ 值设为 $k$。

证毕。

问题转化成了这样：

Alice 必须在 $\le 1$ 次操作后完成否则会被 Bob 破坏。

实现过程很简单。

如果一个节点的子树 $\operatorname{mex}$ 为 $k$ 或操作一次可以使 $\operatorname{mex}$ 为 $k$，则 Alice 必胜。

[Code](https://netcut.cn/p/0f9f6108e4d4d392)

---

### 题解 7：题解：AT_arc162_c [ARC162C] Mex Game on Tree

- 作者：CatFromMars（UID 350270）
- 发布时间：2025-11-20 15:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wukoyskg

电信诈骗。

Bob 只要每次填 $K$ 就能保证这个点所有祖先上的子树都非法。于是假设 Alice 有一种填法能使得 $u$ 合法，Bob 只要往里面填一个 $K$ 就能使得方案行不通，除非 Alice 需要只用填一个或者根本不用填。

于是子树 $u$ 合法当且仅当它已经被填满并且 mex 值为 $K$，或者它只剩下一个空才会被填满并且填满后 mex 值可以为 $K$（填之前 mex 就是 $K$，或者 $K$ 位置为空并且 $[0, K)$ 内有且仅有 $1$ 个没有被填上）。

暴力求 mex 即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1e3;
int n, qk;
vector <int> gra[N + 10];
bool flag[N + 3][N + 3];
int siz[N + 10], val[N + 10], ans = 0;
void dfs(int u, int fa) {
	siz[u] = (val[u] == -1);
	if(val[u] != -1) flag[u][val[u]] = 1;
	for(int i = 0; i < gra[u].size(); i++) {
		int v = gra[u][i];
		if(v == fa) continue;
		dfs(v, u);
		siz[u] += siz[v];
		for(int j = 0; j <= n; j++)
			flag[u][j] |= flag[v][j];
	}

	if(siz[u] <= 1) {
		int mex = 0, cnt = 0;
		for(int i = 0; i <= n + 1; i++)
			if(!flag[u][i]) {
				mex = i;
				break;
			}
		for(int i = 0; i < qk; i++) cnt += (1 - flag[u][i]);
		if(mex == qk || (siz[u] == 1 && cnt == 1 && !flag[u][qk])) {
			ans = 1;
			return ;
		}
	}
}
void init() {
	cin >> n >> qk;
	for(int i = 2, x; i <= n; i++) cin >> x, gra[x].push_back(i);
	for(int i = 1; i <= n; i++) cin >> val[i];
	dfs(1, 0);
	if(ans) cout << "Alice\n";
	else cout << "Bob\n";

	ans = 0;
	for(int i = 1; i <= n; i++) {
		siz[i] = 0;
		for(int j = 0; j <= n; j++) flag[i][j] = 0;
		gra[i].clear();
	}
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	int T; cin >> T;
	while(T--) init();
}
```

---

### 题解 8：题解：AT_arc162_c [ARC162C] Mex Game on Tree

- 作者：wangshulin（UID 798004）
- 发布时间：2024-08-08 13:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e2h1eerm

# 前言
一道诈骗题。
# 思路
首先不难发现，Bob 的最优策略一定是填上颜色 $k$，因为一个点的子树中有 $k$ 之后，它的 $\operatorname{mex}$ 一定不为 $k$，进而可以知道，在一个点的子树中，如果只有一个空位，那么 Alice 还可能一击必胜，但是如果有大于等于两个空位，那么 Bob 必定能占领其中的一个使得 Alice 无法得逞，所以就按照以上方法判断即可。
# 代码

```cpp
#include<stdio.h>
#include<algorithm>
#include<string.h>
const int N=1005;
struct node{
	int x,y,nxt;
}p[2*N];
int Q,n,k,x,y,cnt,cdfn,h[N],col[N],ccol[N],dfn[N],rnk[N],bot[N];
bool f;
void in(int x,int y){
	p[++cnt].x=x,p[cnt].y=y;
	p[cnt].nxt=h[x],h[x]=cnt;
}
void dfs(int x){
	dfn[x]=++cdfn,rnk[cdfn]=x;//dfn 为 dfs 序，rnk 为 dfn 转编号
	for(int k=h[x];k;k=p[k].nxt){
		int y=p[k].y;
		dfs(y);
	}
	bot[x]=cdfn;//子树中 dfn 最大的
}
int main(){
	scanf("%d",&Q);
	while(Q--){
		memset(h,cnt=cdfn=0,sizeof(h));
		scanf("%d%d",&n,&k);
		for(int i=2;i<=n;i++){
			scanf("%d",&x);
			in(x,i);
		}
		for(int i=1;i<=n;i++){
			scanf("%d",&col[i]);
			if(col[i]==-1) col[i]=n+1;
		}
		dfs(1);
		f=false;//false 为 Bob 胜利
		for(int i=1;i<=n;i++){
			memset(ccol,0,sizeof(ccol));
			for(int j=dfn[i];j<=bot[i];j++){//小技巧，通过 dfs 序来遍历子树
				ccol[col[rnk[j]]]++;
			}
			if(ccol[k]||ccol[n+1]>1) continue;//空位大于一个或者已经有 k
			int s=0;
			for(int i=0;i<k;i++){//让 k 成为 mex 的阻碍是 0->k-1 的颜色有一些没有
				if(!ccol[i]) s++;
			}
			if(ccol[n+1]==1){//一个空位 
				if(s<=1) f=true;//一个空位且再填上一个原来没有的颜色就可以让 mex 变成 k
			}else{//没有空位
				if(!s) f=true;//如果没有空位且本来 mex 就为 k
			}
		}
		if(f) printf("Alice\n");
		else printf("Bob\n");
	}
	return 0;
}
```

---

### 题解 9：[ARC162C] Mex Game on Tree 题解

- 作者：User_Unauthorized（UID 746760）
- 发布时间：2024-02-21 10:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/usonr8vc

可以发现若 Bob 在某个节点填了值 $K$，那么会直接导致其根链上的所有节点均不可能满足要求。

因此若某个节点的子树内有不小于两个空位，那么 Alice 一定无法使该子树满足要求。

若某节点子树内有一个空位且可以通过填上这一空位使其合法，那么 Alice 可以在第一次操作中操作该节点进而胜利。

若某节点子树内不存在空位且 mex 值合法，那么 Alice 胜利。

反之若 Alice 操作某个空位，Bob 只需要找到与这个空位的根链交集最多的空位并填写 $K$ 即可。可以发现 Bob 选择的节点一定可以覆盖当前状态下 Alice 选择的节点的根链上所有子树内有空位的节点，进而 Bob 必胜。

---

