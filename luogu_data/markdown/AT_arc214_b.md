# AT_arc214_b [ARC214B] Missing Number in Graph

- 难度：提高+/省选−（difficulty=4）
- 标签：搜索, 位运算, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc214_b

## 题目描述

有一个连通的简单无向图，包含 $N$ 个顶点和 $M$ 条边，顶点编号为 $1, \dots ,N$，边编号为 $1, \dots ,M$。第 $i$ 条边连接顶点 $A_i$ 和 $B_i$。此外，还有 $N+1$ 张卡片，分别写有 $0$ 到 $N$ 的整数。

Snuke 按如下顺序进行了操作：

1. 将每个顶点放上一张卡片，剩下的一张卡片被他吃掉。
2. 对于每一条边 $i\ (1 \le i \le M)$，在第 $i$ 条边上写下放在顶点 $A_i$ 和 $B_i$ 上的卡片上数字的按位异或（bitwise XOR）结果。记该数为 $X_i$。
3. 丢弃所有放在顶点上的卡片。

现在给定关于图的信息（$N,M,A_1,\dots ,A_M,B_1,\dots ,B_M,X_1,\dots ,X_M$），请确定 Snuke 吃掉的卡片上的整数。如果不能唯一确定，输出 `-1`。保证所给的 $X$ 能通过题目中的操作得到。

给定 $T$ 组测试数据，请求解每组数据。

什么是按位异或（bitwise XOR）？非负整数 $A$ 和 $B$ 的按位异或 $A \oplus B$ 定义如下：

- $A \oplus B$ 的二进制表示中，第 $2^k$ 位（$k \geq 0$）如果 $A$ 和 $B$ 的二进制表示中同一位正好有一个为 $1$，则为 $1$，否则为 $0$。

例如，$3 \oplus 5 = 6$（二进制：$011 \oplus 101 = 110$）。
一般情况下，$k$ 个非负整数 $p_1,p_2,p_3,\dots,p_k$ 的按位异或定义为 $(\dots((p_1 \oplus p_2) \oplus p_3) \oplus \dots \oplus p_k)$，且可以证明，这与运算的顺序无关。

## 输入格式

输入由标准输入给出，格式如下：

> $T$  $\text{case}_1$  $\text{case}_2$  $\vdots$  $\text{case}_T$

每组测试数据格式如下：

> $N$   $M$  $A_1$   $B_1$   $X_1$  $A_2$   $B_2$   $X_2$  $\vdots$  $A_M$   $B_M$   $X_M$

## 输出格式

输出共 $T$ 行。

第 $i$ 行输出第 $i$ 组测试数据 Snuke 吃掉的卡片上的整数；如果无法唯一确定，则输出 `-1`。

## 样例

### 样例输入 #1

```text
3
2 1
1 2 3
1 0
4 4
2 1 4
1 3 5
1 4 7
2 3 1
```

### 样例输出 #1

```text
0
-1
2
```

## 提示

### 样例解释 1

对于第一组测试数据，图如下所示。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc214_b/15063facc0e603b14b22609061747f0de579c8c97f36a603b7e6980b37c67ea8.png)

顶点 $1$ 和 $2$ 上可能的卡片数字对有 $(1,2)$ 和 $(2,1)$，无论哪种，Snuke 吃掉的卡片上的数字都是 $0$。

对于第二组测试数据，Snuke 吃掉卡片的数字可能是 $0$ 或 $1$，都成立。

对于第三组测试数据，图如下所示。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc214_b/fbf68b714d2ace7650ff055a1f5defc8440b24e51a6c06c6c08bcb72f002925a.png)

### 数据范围

- $1 \le T \le 10^4$
- $1 \le N \le 2 \times 10^5$
- $0 \le M \le 2 \times 10^5$
- $1 \le A_i,B_i \le N$
- 给定的图是连通的简单无向图。
- $X_1,\dots ,X_M$ 可以通过上述操作得到。
- 所有测试用例 $N$ 之和不超过 $2 \times 10^5$。
- 所有测试用例 $M$ 之和不超过 $2 \times 10^5$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_arc214_b [ARC214B] Missing Number in Graph

- 作者：ran_qwq（UID 743048）
- 发布时间：2026-02-10 16:23
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/0pa095by

因为图联通且保证有解，所以自由元只有一个，即确定 $a_1$ 可以确定整张图。先 dfs 一遍，求出 $d_i=a_i\oplus a_1$ 的值。

题目给的限制相当于 $\forall i,a_1\oplus d_i<n+1$。枚举 $a_1\oplus d_i$ 与 $n+1$ 不同的位 $j$，比 $j$ 高的位要相同，第 $j$ 位前者是 $0$，后者是 $1$。这对 $a_1$ 的限制形如“$a_1$ 要在一个区间 $[l,r]$ 内”。所以一个 $i$ 的限制形如“$a_1$ 要在 $O(\log n)$ 个区间 $[l_j,r_j]$ 中的任意一个内”。

求出 $l_j,r_j$ 后，用差分前缀和找出所有满足所有条件的位置 $\{a_1\}$。知道了 $a_1$ 后，可推出 $\bigoplus\limits_{i=1}^na_i$，再异或上 $\bigoplus\limits_{i=0}^ni$ 可求出未出现的数。

[这是代码。](https://atcoder.jp/contests/arc214/submissions/73179848)

---

### 题解 2：题解：AT_arc214_b [ARC214B] Missing Number in Graph

- 作者：System32（UID 766582）
- 发布时间：2026-02-10 19:00
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/v0j4xi75

可爱的结论题！

题目保证了给出的图一定联通且合法。那么根据异或的性质推出每个点和 $1$ 号点上的值的异或和。

设点上的值构成的序列为 $a$，异或上一号点的值之后的序列为 $b$，那么当 $n$ 为偶数，$\bigoplus a= \bigoplus b$，可以确定出被吃掉的值。当 $n$ 为奇数，$\bigoplus a = a_1\oplus (\bigoplus b)$，即我们只知道被吃掉的值和 $a_1$ 的异或和，无法确定。

:::info[Code]
```cpp
int xr[200010];
vector<pair<int, int>> G[200010];

void mika() {
    int n, m;
    sr >> n >> m;
    for (int i = 1; i <= n; i++) {
        G[i].clear();
        xr[i] = -1;
    }
    for (int i = 1; i <= m; i++) {
        int u, v, w;
        sr >> u >> v >> w;
        G[u].push_back({v, w});
        G[v].push_back({u, w});
    }
    if (n % 2 == 1) {
        sw << -1 << endl;
        return;
    }
    queue<int> q;
    q.push(1);
    xr[1] = 0;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (auto e : G[u]) {
            int v = e.first;
            int w = e.second;
            if (xr[v] == -1) {
                xr[v] = w ^ xr[u];
                q.push(v);
            }
        }
    }
    int ans = 0;
    for (int i = 1; i <= n; i++) {
        ans ^= i;
    }
    for (int i = 2; i <= n; i++) {
        ans ^= xr[i];
    }
    sw << ans << endl;
}

int main(int argc, char const *argv[]) {
    ios::sync_with_stdio(false);
    int T;
    sr >> T;
    while (T--) {
        mika();
    }
    return 0;
}
```
:::

---

### 题解 3：题解：AT_arc214_b [ARC214B] Missing Number in Graph

- 作者：tallnut（UID 1037586）
- 发布时间：2026-02-10 11:27
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/m6jao0qj

诈骗题。

给了一张连通图，以及每条边两端数字的异或值。于是很容易想到设一个点（不妨设 $1$ 号点）的值为 $x$，对图 BFS 一次可以将所有点的权值用 $x$ 表示为 $x\oplus a_u$，其中 $a_u$ 是可以算出的常数。

由此我们也可以发现，给的那张图中，如果 $m\ge n$ 那就是骗你的，只有一颗树就够了。多余的边上都有 $(x\oplus a_u)\oplus(x\oplus a_v)=(a_u\oplus a_v)=w$，又因为题目保证了没有冲突，所以这些边都没有意义。

异或有基本性质：对同一个数异或偶数次就会把它消掉变成 $0$。因此当 $n$ 为偶数时，直接把所有 $a_u$ 异或起来就是所有点权的异或和，记为 $v_1$，$x$ 被异或了 $n$ 次消掉了。而所有点权是 $0\sim n$ 扔掉一个数，记 $v_2=\oplus_{i=1}^n i$，$v_1\oplus v_2$ 就是扔掉的那个数。

奇数时这个做法就会出问题，因为 $x$ 被异或了奇数次消不掉。猜想此时一定会有多解，考虑构造。

> 对于构造多解问题，常见的方法是在一个解上调整。
>
> 构造：将一个解中的所有点权全部异或上 $1$。
>
> 证明这个解确实符合条件且与原先的不同。
> - 是合法解：因为 $n$ 是奇数，所以异或上 $1$ 不会导致这个数 $>n$；又显然不会导致数 $<0$，所以异或后所有数依然 $\in[0,n]$。又因为对于原先的两个点权 $x\ne y$，即 $x\oplus y\ne0$，它们异或一后变为 $(x\oplus1),(y\oplus1)$，异或和 $(x\oplus1)\oplus(y\oplus1)=x\oplus y\ne0$，所以异或后所有数依然不相等。
> - 与原先解不同：假设在一张虚拟图上从每个点权 $x$ 向新点权 $x\oplus1$ 连边，则整张图一定由若干个二元环组成。而 $n$ 是奇数，因此必存在一个二元环，使得该环内两个点权只有一个点权出现过，那么这个数异或之后的数必定是新的。

:::success[代码]
[提交记录](https://atcoder.jp/contests/arc214/submissions/73155056)。

```cpp
#include <bits/stdc++.h>
#define rep1(i,x,y) for (int i = (x);i <= (y);i++)
using namespace std;
const int N = 2e5 + 10;
int n,m,u,v,w;
bool vis[N];
int a[N],q[N];
vector<pair<int,int>> g[N];
void solve()
{
	cin >> n >> m;
	rep1(i,1,n)
	{
		g[i].clear();
		vis[i] = false;
	}
	rep1(i,1,m)
	{
		cin >> u >> v >> w;
		g[u].push_back({w,v});
		g[v].push_back({w,u});
	}
	int hd = 1;
	int tl = 2;
	q[1] = 1;
	a[1] = 0;
	vis[1] = true;
	while (hd < tl)
	{
		int u = q[hd++];
		for (auto v : g[u])
			if (!vis[v.second])
			{
				vis[v.second] = true;
				a[v.second] = a[u] ^ v.first;
				q[tl++] = v.second;
			}
	}
	int xr = 0;
	rep1(i,1,n)
		xr ^= i;
	int ans = 0;
	rep1(i,1,n)
		ans ^= a[i];
	if (n % 2 == 1)
	{
		cout << "-1\n";
		return;
	}
	cout << (ans ^ xr) << '\n';
}
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    int t;
	cin >> t;
    while (t--)
        solve();
}
```
:::

---

### 题解 4：题解：AT_arc214_b [ARC214B] Missing Number in Graph / [SNOW] - 40

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-02-10 11:21
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ju6177bu

竞选最搞笑奇异做法。

---

首先我们假设已知一个点，那么边上的异或关系等价于第 $i$ 位与这个点相同 / 不同。

然后这个关系显然是可以压缩的，我们可以把图变成一个以已知点为中心的菊花。

那么接下来的部分就是已知一个长度为 $n$ 的序列 $a$，你需要选定一个整数 $0\le p\le n$，令 $b_i=a_i\oplus p$，求所有可以满足 $\max b_i\le n$ 的 $p$ 所得到的 $\operatorname{mex}{b_i}$，如果得到结果不唯一返回无解。

考虑先求一个答案出来。

我们把序列插进字典树，然后对所有的 $p$ 求最大异或对，把可行的 $p$ 先搜出来。

接下来我们把一个 $p$ 赋值给菊花的中心点，在原图上把 $b$ 给算出来，接着求 $\text{mex}$ 就做完了。

那么怎么判是否无解呢。

我们假设这一周目出产的答案是 $d$。

如果存在 $p\oplus d=a_i$，那么根据异或的性质就有 $a_i\oplus p=d$，所以这一周目出产的答案一定不是 $d$。

于是直接把 $a_i$ 扔桶里然后对每个 $p$ 根据这个答案检测一遍就做完了。

我粘了好几个做梦也想不到可以放在一起的板子进来，这也太牛了。码风有些凌乱。

时间复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define lowbit(x) x&(-x)
#define mod 998244353
#define int long long
#define inf 1000000000000000000
using namespace std;
int nex[200005*32][2],tot;
void insert(int x){
	int u=0;
	for(int i=31;i>=0;i--)
	{
		int &son = nex[u][x >> i & 1];
		if (!son) son = ++tot; 
		u=son;
	}
}
int find(int x){
	int u=0,res=0;
	for(int i=31;i>=0;i--){
		if(nex[u][(x>>i&1)^1])res+=(1<<i),u=nex[u][(x>>i&1)^1];
		else u=nex[u][(x>>i&1)];
	}
	return res;
}

vector<pair<int,int>>ve[200005];
bool vis[200005];
int f[200005];
void dfs(int x,int p){
    f[x]=p;
    vis[x]=1;
    for(int i=0;i<ve[x].size();i++)
    if(!vis[ve[x][i].first])
    dfs(ve[x][i].first,p^ve[x][i].second);
}
void solve(){
    int n,m;
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    ve[i].clear(),vis[i]=0;
    while(m--){
        int u,v,q;
        cin>>u>>v>>q;
        ve[u].push_back({v,q});
        ve[v].push_back({u,q});
    }
    dfs(1,0);
    map<int,bool>mp;
    for(int i=0;i<=tot;i++)
    nex[i][0]=nex[i][1]=0;
    tot=0;
    for(int i=1;i<=n;i++)
    insert(f[i]),mp[f[i]]=1;
    vector<int>vee;
    for(int i=0;i<=n;i++)
    if(find(i)<=n)vee.push_back(i);
    for(int i=1;i<=n;i++)
    vis[i]=0;
    dfs(1,vee[0]);
    bitset<200005>bt;
    bt.set();
    for(int i=1;i<=n;i++)
    bt[f[i]]=0;
    int ans=bt._Find_first();
    for(int i=1;i<vee.size();i++)
    if(mp[vee[i]^ans]){
        cout<<-1<<'\n';
        return;
    }
    cout<<ans<<'\n';
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    int t=1;
    cin>>t;
    while(t--)solve();
    return 0;
}
//「欸，你要给我什么奖品？」
// 兴奋无比的爱丽洁跑到我跟前，露出满面微笑。

// 所以我也煞有介事对她宣布：
//「我买你喜欢的衣服送你，要几件都可以。这就是奖品。」
```

---

### 题解 5：题解：AT_arc214_b [ARC214B] Missing Number in Graph

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-02-10 14:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ly36ujhz

# 题意
有一张 $n$ 个点的连通无向图，在 $0\sim n$ 中取 $n$ 个（剩下一个）数分别赋给每个节点，给出每条边两个节点权值异或和，求**剩下的**那个数可能是多少。保证有解，如果多解输出 `-1`，否则输出唯一解。

# 做法
以下 $\oplus$ 为异或运算。

首先，异或具有如下优秀的性质：
1. **异或的逆运算是它自己**。即 $a\oplus b\oplus b=a$，$a\oplus a=0$。
2. 结合律。$a\oplus b\oplus c=a\oplus(b\oplus c)$。

设节点 $1$ 的权值是 $x$。则因为刚才的两条性质，其它节点的权值都可以表示成 $x\oplus b_i$ 的形式，使用 DFS 即可求出 $b_i$。

令 $S=0\oplus 1\oplus\ldots\oplus n$，则若 $S$ 异或上所有的权值（即 $x\oplus b_i$），则由性质 1，得到的就是剩下的那个数。

当 $n$ 是偶数时，所有 $x\oplus b_i$ 异或上正好把 $x$ 抵消了，因此直接把 $S$ 和所有 $b_i$ 异或上即可。

当 $n$ 是奇数时，还剩一个 $x$ 没抵消，这是我们不想看到的。再加上样例没给较大的 $n$ 是奇数的数据，我们不妨猜测 $n$ 是奇数时一定有多解。

假设 $n$ 是奇数时有一组解，则把 $x$ 异或上 $1$ 时，所有权值都异或上了 $1$，由第一条性质显然每条边两点异或和不变。

但是会不会出现异或上 $1$ 之后权值超过 $n$ 呢？不会，因为 $n$ 是奇数，此时一个数异或上 $1$ 会执行如下变换：
```
0 <=> 1
2 <=> 3
...
n-1 <=> n
```
不会出现超过 $n$ 的数。

于是 $n$ 为奇数时肯定多解，输出 `-1` 即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define pr pair<int,int>
#define fi first
#define se second
#define endl '\n'
using namespace std;
const int N=200005;
int t,n,m,a[N],vis[N]; // 题解里的 b 是代码里的 a
vector<pr>g[N];
void dfs(int x){ // DFS 求 a
	vis[x]=1;
	for(auto i:g[x]){
		int v=i.fi,w=i.se;
		if(!vis[v]){
			a[v]=a[x]^w;
			dfs(v);
		}
	}
}
inline void solve(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)g[i].clear(),vis[i]=0; // 多测要清空
	for(int i=1;i<=m;i++){
		int u,v,w;
		cin>>u>>v>>w;
		g[u].emplace_back(v,w);
		g[v].emplace_back(u,w);
	}
	if(n&1){ // n 是奇数，直接 -1
		cout<<"-1\n";
		return;
	}
	a[1]=0; // a[1]=x^x=0
	dfs(1); // 跑 dfs
	int p=0; // 题解里的 S 是代码里的 p
	for(int i=1;i<=n;i++)p^=i; // 求 p
	for(int i=1;i<=n;i++)p^=a[i]; // 异或上所有 a
	cout<<p<<'\n'; // 输出
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>t;
	while(t--)solve();
	return 0;
}
```
:::

---

### 题解 6：arc214b

- 作者：Liyunze123（UID 816821）
- 发布时间：2026-02-10 19:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kp0wfjmr

不妨设第一张卡上的数字为 $x$，则可以用 $x$ 异或 $k_i$ 表示其他卡上的数字。

显然有 $x$ 异或 $k_i \le n$。可以证明满足全部 $n-1$ 个限制的 $x$ 一定合法。

对于每个合法的 $x$，可以计算出被吃掉的卡上面的数字，计算方法如下：
- 根据异或的性质，将 $x$ 异或 $n-1$ 遍，再异或上所有 $k_i$，再异或一遍 $0$ 到 $n$，即为答案。通过预处理可以 $O(1)$ 的求。

问题变成了解 $x$ 异或 $k_i \le n$。

将其转化为 $x=k_i$ 异或 $p$，其中 $1 \le p \le n$。考虑固定 $n$ 的前 $k$ 位，可证后面的位变动时，异或出来的值是连续一段。用线段树维护即可。

上代码吧。
```
#include<bits/stdc++.h>
#define N 400010
using namespace std;
int t,n,m,a,b,c,e[N*2],ne[N*2],q[N*2],h[N],idx,cnt[N],st[N*2],tr[N*4],la[N*4],ans,f[22];
void add(int a,int b,int c){e[++idx]=b,q[idx]=c,ne[idx]=h[a],h[a]=idx;}
void dfs(int i){
	st[i]=1;
	for(int w=h[i];w;w=ne[w])if(!st[e[w]])cnt[e[w]]=cnt[i]^q[w],dfs(e[w]);
}
void build(int i,int l,int r){
	tr[i]=la[i]=0;
	if(l==r)return;
	int m=(l+r)/2;
	build(i*2,l,m),build(i*2+1,m+1,r);
}
void pd(int i){la[i*2]+=la[i],la[i*2+1]+=la[i],tr[i*2]+=la[i],tr[i*2+1]+=la[i],la[i]=0;}
void add(int i,int l,int r,int ql,int qr){
	if(ql>r||qr<l)return;
	if(ql<=l&&qr>=r){tr[i]++,la[i]++;return;}
	int m=(l+r)/2;
	pd(i),add(i*2,l,m,ql,qr),add(i*2+1,m+1,r,ql,qr),tr[i]=max(tr[i*2],tr[i*2+1]);
}
int query(int i,int l,int r,int k){
	if(l==r)return tr[i];
	int m=(l+r)/2;pd(i);
	if(k<=m)return query(i*2,l,m,k);
	else return query(i*2+1,m+1,r,k);
}
int main(){
	scanf("%d",&t);
	while(t--){
		int s=0;
		scanf("%d%d",&n,&m),idx=0,ans=0;build(1,0,n),memset(f,0,sizeof(f));
		for(int w=0;w<=n;w++)h[w]=0,cnt[w]=st[w]=0,s^=w;
		for(int w=1;w<=m;w++)scanf("%d%d%d",&a,&b,&c),add(a,b,c),add(b,a,c);
		dfs(1);
		for(int w=0;w<=21;w++)f[w]=(n>>w&1);
		for(int w=2;w<=n;w++){
			s^=cnt[w];
			int p=0;
			for(int x=21;x>=0;x--)if(f[x]){
				if((((cnt[w]>>x)<<x)^p)<=n)
					add(1,0,n,((cnt[w]>>x)<<x)^p,min((((cnt[w]>>x)<<x)^p)+(1<<x)-1,n));
				p+=(1<<x);
			}
			if(n^cnt[w]<=n)add(1,0,n,n^cnt[w],n^cnt[w]);
		}
		for(int w=0;w<=n;w++)st[w]=0;
		for(int w=0;w<=n;w++)if(query(1,0,n,w)==n-1){
			if(n%2!=0)st[s^w]=1;
			else st[s]=1;
		}
		for(int w=0;w<=n;w++)ans+=st[w];
		if(ans>=2)printf("-1\n");
		else for(int w=0;w<=n;w++)if(st[w])printf("%d\n",w);
	}
	return 0;
}
```

---

### 题解 7：题解：AT_arc214_b [ARC214B] Missing Number in Graph

- 作者：easy42（UID 1380111）
- 发布时间：2026-02-10 14:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dzgq9nqy

## **题目翻译**

有 $N$ 个顶点 $M$ 条边的连通无向图。  
有 $N+1$ 张卡片，数字分别是 $0, 1, \dots, N$。  
Snuke 的操作：  

1. 把 $N$ 张卡片分别放到 $N$ 个顶点上，**剩下的一张卡片**被吃掉，设它的数字为 $K$。  
2. 对于每条边 $i$，其两端卡片数字的异或值等于给定的 $X_i$。  
3. 丢弃所有顶点卡片。

已知 $N, M, A_i, B_i, X_i$，问被吃掉的卡片数字 $K$ 能否唯一确定。  
若唯一确定则输出 $K$，否则输出 $-1$。

---

## **思路分析**

设 $p_u$ 为放在顶点 $u$ 上的卡片数字。  
那么对于边 $(A_i, B_i, X_i)$，有：

$$
p_{A_i} \oplus p_{B_i} = X_i
$$
### **异或方程组**

由于卡片数字是 $0$ 到 $N$ 的排列中缺了一个数 $K$。因此，$\{p_1, p_2, \dots, p_N\}$ 是 $\{0,1,\dots,N\} \setminus \{K\}$。缺的那个数 $K$ 就是被吃掉的卡片数字。
### **推导 $p_i$ 关系**

从一个点开始，令 $q_1 = 0$，然后利用边的约束，可以 DFS 算出所有点的 $q_u$，使得对于每条边 $(A_i, B_i, X_i)$：

$$
q_{A_i} \oplus q_{B_i} = X_i
$$

于是我们得到**一组解** $(q_1, q_2, \dots, q_N)$。  
注意：如果真实卡片值是 $p_u$，那么有：

$$
p_u = q_u \oplus d
$$

其中 $d$ 是一个全局异或常数。  

### **利用卡片集合的条件**

我们要求 $d$ 和 $K$ 使得：
- $q_u \oplus d$ 互不相同（因为 $p_u$ 互不相同）。
- $\{q_u \oplus d\} \subset \{0,\dots,N\}$，并且恰好缺少 $K$。

### **考虑 N 的奇偶性**

这里需要注意到一个重要性质，当 $n$ 是偶数时：

$$
\bigoplus_{u=1}^N p_u = \bigoplus_{u=1}^N (q_u \oplus d) = \left(\bigoplus_{u=1}^N q_u\right)
$$

又因 $p_u$ 为 $0$ 到 $n$ 中缺少一个 $ans$，所以将 $\bigoplus_{u=1}^N p_u$ 与 $0$ 到 $n$ 异或即为答案。

当 $n$ 为奇数时，如果我们已经找出了一个解，将每个点的末位反转，即有一个新的解。故有多解。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
namespace fast_IO {
#define IOSIZE 100000
	char ibuf[IOSIZE], obuf[IOSIZE], *p1 = ibuf, *p2 = ibuf, *p3 = obuf;
#define getchar() ((p1==p2)and(p2=(p1=ibuf)+fread(ibuf,1,IOSIZE,stdin),p1==p2)?(EOF):(*p1++))
#define putchar(x) ((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
#define isdigit(ch) (ch>47&&ch<58)
#define isspace(ch) (ch<33)
	template<typename T> inline T read() { T s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s * w; }
	template<typename T> inline bool read(T &s) { s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s *= w, true; }
	template<typename T> inline void print(T x) { if (x < 0) putchar('-'), x = -x; if (x > 9) print(x / 10); putchar(x % 10 + 48); }
	inline bool read(char &s) { while (s = getchar(), isspace(s)); return true; }
	inline bool read(char *s) { char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) *s++ = ch, ch = getchar(); *s = '\000'; return true; }
	inline void print(char x) { putchar(x); }
	inline void print(char *x) { while (*x) putchar(*x++); }
	inline void print(const char *x) { for (int i = 0; x[i]; i++) putchar(x[i]); }
	inline bool read(std::string& s) { s = ""; char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) s += ch, ch = getchar(); return true; }
	inline void print(std::string x) { for (int i = 0, n = x.size(); i < n; i++) putchar(x[i]); }
	inline bool read(bool &b) { char ch; while(ch=getchar(), isspace(ch)); b=ch^48; return true; }
	inline void print(bool b) { putchar(b+48); }
	template<typename T, typename... T1> inline int read(T& a, T1&... other) { return read(a) + read(other...); }
	template<typename T, typename... T1> inline void print(T a, T1... other) { print(a), print(other...); }
	struct Fast_IO { ~Fast_IO() { fwrite(obuf, p3 - obuf, 1, stdout); } } io;
	template<typename T> Fast_IO& operator >> (Fast_IO &io, T &b) { return read(b), io; }
	template<typename T> Fast_IO& operator << (Fast_IO &io, T b) { return print(b), io; }
#define cout io
#define cin io
#define endl '\n'
} using namespace fast_IO;
int q;
int n,m;
int a[200005];
int b[200005]; 
int x[200005];
unordered_set<int>ds;
struct edge{
	int vv,w;
};
vector<edge>v[200005];
bool t[200005];
int f[200005];
bool r[200005];
void dfs(int xt){
	for(int i=0;i<v[xt].size();i++){
		if(!t[v[xt][i].vv]){
			f[v[xt][i].vv]=f[xt]^v[xt][i].w;
			t[v[xt][i].vv]=1;
			dfs(v[xt][i].vv);
		}
	}
}
signed main(){
	cin>>q;
	while(q--){
		cin>>n>>m;
		for(int i=1;i<=n;i++){
			v[i].clear();
		}
		for(int i=1;i<=m;i++){
			cin>>a[i]>>b[i]>>x[i];
			v[a[i]].push_back({b[i],x[i]});
			v[b[i]].push_back({a[i],x[i]});
		}	
		for(int i=0;i<=n;i++){
			t[i]=0;
			f[i]=0;
			r[i]=0;
		}
		t[1]=1;
		f[1]=0;
		dfs(1);
		int ans=0;
		if(n%2==0){
			for(int i=1;i<=n;i++){
				if(t[i]) ans^=f[i];
			}
			for(int i=0;i<=n;i++){
				ans^=i;
			}
			cout<<ans<<endl;
		}
		else{
			cout<<-1<<endl;
		}		
	}
	return 0;
}
```

---

### 题解 8：题解：AT_arc214_b [ARC214B] Missing Number in Graph

- 作者：include13_fAKe（UID 490484）
- 发布时间：2026-02-10 13:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7brwzxnz

# B - Missing Number in Graph

建议难度：黄。

[洛谷 Link](https://www.luogu.com.cn/problem/AT_arc214_b)、[AtCoder Link](https://atcoder.jp/contests/arc214/tasks/arc214_b)。

~~感谢这题的图是联通的。~~

对于每一个二进制位，我们提取出边权的这一位。若为 $0$ 则两边相同，为 $1$ 两边不同。

然后得到为 $0$ 和为 $1$ 的点的个数（可以交换）。如果钦定**这一位为 $0$ 的一个数未出现**和**这一位为 $1$ 的一个数未出现**都能成立，则答案不确定。

赛时一直都在想着给点赋权值，但题目没有要求且不需要这么做。

时间复杂度 $O(n\log n)$。做的太慢了，赛时还发了一发罚时。

:::success[代码]

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
} 
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
}
//首先 BFS 判断出这个位置的这一位的值  
const int N=5*114514;
vector<pair<int,int> > g[N];
int col[N];
int _0,_1; 
int _a,_b;

int n,m;
void solve(){
	n=read(),m=read();
	for(int i=1;i<=m;i++){
		int u=read(),v=read(),w=read();
		g[u].push_back(mp(v,w)),g[v].push_back(mp(u,w));
	}
	int flag=0,include13=0;	//include13 是如果有解就最终输出的答案 	 
	for(int _=1;_<=8388608;_*=2){
		_0=_1=_a=_b=0;
		for(int i=0;i<=n;i++){
			if((i&_)==0)	_0++;
			else	_1++;
			col[i]=-1;
		}	//代表这里的 col  
		queue<int> q;
		col[1]=0;
		q.push(1);
		while(!q.empty()){
			int u=q.front();
			q.pop();
			for(int i=0;i<g[u].size();i++){
				int v=g[u][i].first,w=((g[u][i].second&_)!=0);
				if(col[v]!=-1)	continue;
//				cout<<'#'<<u<<'|'<<v<<' '<<w<<endl;
				col[v]=(col[u]+w)%2;
				q.push(v);
			}
		} 
		for(int i=1;i<=n;i++){
			if(col[i]==0)	_a++;
			else	_b++;
		}
		int f1=0,f2=0;
		if((_0==_a+1&&_1==_b)||(_0==_b+1&&_1==_a))	f1=1;	//代表缺失的数这一位可以为 0 
		if((_0==_a&&_1==_b+1)||(_0==_b&&_1==_a+1))	f2=1; 	//代表缺失的数这一位可以为 1 
		if(f1&&f2)	flag=1;
		include13+=f2*_;
//		cout<<'#'<<f1<<' '<<f2<<' '<<_0<<' '<<_1<<' '<<_a<<' '<<_b<<endl;
	}
	if(flag)	write2(-1);
	else	write2(include13);
	for(int i=1;i<=n;i++){
		g[i].clear();
	}
	return;
}
#undef int
int main(){
	#define int long long
	int T=read();
	while(T--)	solve();
	return 0;
}//一定要挽回罗琪钧的遗憾啊，一定会挽回罗琪钧的遗憾的！ 
```


:::

其实机房大众分也就 AB。

---

