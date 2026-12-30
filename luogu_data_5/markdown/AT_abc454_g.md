# AT_abc454_g [ABC454G] Mode in the Subtree

- 难度：提高+/省选−（difficulty=5）
- 标签：树上启发式合并
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc454_g

## 题目描述

给定一棵 $N$ 个点的树，以 $1$ 为根，节点 $i$ 的父亲为 $p_i$，颜色为 $c_i$。对于每个节点 $i$ 求其子树中的众数出现次数 $m_i$，以及众数的种类数 $k_i$。

**本题使用特殊的输入输出格式**。对于输入，读入 $N,\mathrm{seed},M,F,q_2 \sim q_M,d_1 \sim d_M$ 后，用以下伪代码生成 $p_2\sim p_N,c_1\sim c_N$，其中 `2^31` 表示 $2^{31}$：

```plain
state = seed

for i=2 to N:
 if i <= M:
   p[i] = q[i]
 else:
   p[i] = (state mod (i-1)) + 1
   state = (state * 1103515245 + 12345) mod 2^31

for i=1 to N:
 if i <= M:
   c[i] = d[i]
 else:
   c[i] = (state mod F) + 1
   state = (state * 1103515245 + 12345) mod 2^31
```

对于输出，你只需要输出：

$$\left(\displaystyle \sum_{i=1}^N (m_i \oplus i)\times (k_i \oplus i)\right) \bmod 998244353$$

## 输入格式

第一行四个整数 $N,\mathrm{seed},M,F$。

第二行 $M-1$ 个整数 $q_2 \sim q_M$。

第三行 $M$ 个整数 $d_1 \sim d_M$。

## 输出格式

一行，上面提到的答案。

## 样例

### 样例输入 #1

```text
4 454 4 2
1 2 2
1 2 2 3
```

### 样例输出 #1

```text
29
```

### 样例输入 #2

```text
6 123 2 2
1
1 2
```

### 样例输出 #2

```text
101
```

### 样例输入 #3

```text
15 1 4 5
1 2 3
5 3 1 3
```

### 样例输出 #3

```text
1199
```

## 提示

### 数据范围

- $2 \le N \le 2.5 \times 10^6$
- $1 \le p_i < i$
- $1 \le c_i \le N$
- $1 \le \mathrm{seed} < 2^{31}$
- $2 \le M \le \min(N, 10^5)$
- $1 \le F \le N$
- $1 \le q_i < i$
- $1 \le d_i \le N$
- 所有输入值均为整数。

### 样例解释 1

- $i=1$：$m_1=2, k_1=1, (m_1 \oplus 1) \times (k_1 \oplus 1) = 0$
- $i=2$：$m_2=2, k_2=1, (m_2 \oplus 2) \times (k_2 \oplus 2) = 0$
- $i=3$：$m_3=1, k_3=1, (m_3 \oplus 3) \times (k_3 \oplus 3) = 4$
- $i=4$：$m_4=1, k_4=1, (m_4 \oplus 4) \times (k_4 \oplus 4) = 25$

输出 $0+0+4+25=29$。

### 样例解释 2

这组测试数据中：

- $p = (1, 2, 1, 2, 3)$
- $c = (1, 2, 2, 1, 2, 1)$

### 样例解释 3

这组测试数据中：

- $p = (1, 2, 3, 2, 1, 4, 7, 6, 5, 10, 1, 10, 2, 8)$
- $c = (5, 3, 1, 3, 4, 2, 2, 2, 4, 2, 2, 5, 3, 5, 3)$

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：ABC454G

- 作者：XXh0919（UID 814145）
- 发布时间：2026-04-18 22:27
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/qwhwqslw

终于又在赛时做出了 G。

## 题意

给你一棵 $n$ 个点的有根树，$1$ 为根，$i$ 的父节点为 $p_i$，每一个点都有一个颜色 $c_i$。

定义 $f(i)$ 表示以 $v$ 为根的子树中染上颜色 $i$ 的顶点个数。现在对于 $\forall v\in[1,n]$，你需要找到序列 $f$ 中的最大值 $m_v$ 以及最大值的个数 $k_v$。你只需要输出

$$
\left(\sum_{v=1}^n(m_i\oplus i)\times(k_i\oplus i)\right)\bmod 998244353
$$

的值。序列 $p$ 和序列 $c$ 按照题目要求生成。

## 解法

据说是线段树合并模板呢……可是我用 dsu on tree 过了（似乎也是 dsu on tree 模板）。

显然你可以枚举每一个 $v$ 然后暴力处理出答案，但是这样是 $O(n^2)$ 的，过不了。

但是我们发现，你在上述暴力做法中进行答案合并的时候似乎可以使用 dsu on tree 来优化。具体就是你每次找到子树大小更小的去暴力，子树大小大的你就递归下去处理。

所以我们就先找到每个节点的重儿子（就是子树大小最大的儿子），然后遍历整棵树。对于现在的点 $u$ 和它的一个儿子 $v$，如果 $v$ 是轻儿子，那么就直接暴力，否则就进入 $v$ 的子树并重复这个过程。最后你得到的答案就是以 $u$ 为根的子树的答案，直接记录即可。

最后就把你求到的答案按照那个式子算出来就行了。

时间复杂度 $O(n\log n)$。

::::success[Code]
```cpp
int n, m, F, seed;
int p[N], q[N], c[N], d[N];
vector <int> g[N];
int siz[N], son[N];
int cnt[N], mx, mxcnt;
i64 ansm[N], ansk[N];

void dfs1 (int u, int fa) {
	siz[u] = 1;
	for (int v : g[u]) {
		if (v == fa) continue;
		dfs1 (v, u);
		siz[u] += siz[v];
		if (siz[v] > siz[son[u]]) son[u] = v;//找重儿子
	}
}

void update (int u, int k) {
	cnt[c[u]] += k;
	if (cnt[c[u]] > mx) {
		mx = cnt[c[u]];
		mxcnt = 1;
	} else if (cnt[c[u]] == mx) {
		mxcnt += (k > 0) ? 1 : -1;
	}
	for (int v : g[u]) update (v, k);
}//暴力更改这个点及其子树的答案

void dfs2 (int u, bool xxh) {//xxh 表示 u 是不是上一个点的重儿子
	for (int v : g[u]) {
		if (v != son[u]) dfs2 (v, 0);
	}
	if (son[u]) dfs2 (son[u], 1);//重儿子就递归下去
	for (int v : g[u]) {
		if (v != son[u]) update (v, 1);//轻儿子直接暴力
	}
	cnt[c[u]] ++;
	if (cnt[c[u]] > mx) {
		mx = cnt[c[u]];
		mxcnt = 1;
	} else if (cnt[c[u]] == mx) {
		mxcnt ++;
	}//加入 u 的答案
	ansm[u] = mx, ansk[u] = mxcnt;//记录
	if (!xxh) {
		update (u, -1);
		mx = mxcnt = 0;
	}//u 是轻儿子就把它的贡献清了，因为它的答案已经合并到重儿子上了，避免算重
}

int main () {
    cin >> n >> seed >> m >> F;
    for (int i = 2; i <= m; ++ i) cin >> q[i];
    for (int i = 1; i <= m; ++ i) cin >> d[i];
    ui64 state = seed;
    for (int i = 2; i <= n; ++ i) {
    	if (i <= m) p[i] = q[i];
    	else {
    		p[i] = (state % (i - 1)) + 1;
            state = (state * 1103515245ull + 12345ull) % (1ull << 31);
		}
	}
	for (int i = 1; i <= n; ++ i) {
		if (i <= m) c[i] = d[i];
		else {
			c[i] = state % F + 1;
			state = (state * 1103515245ull + 12345ull) % (1ull << 31);
		}
	}//生成数据
	for (int i = 2; i <= n; ++ i) g[p[i]].eb (i);
	dfs1 (1, 0);
	dfs2 (1, 1);
	mo ans = 0;//自己写的自动取模类
	for (int i = 1; i <= n; ++ i) {
		i64 mm = ansm[i] ^ i, kk = ansk[i] ^ i;
		ans += mo(mm) * mo(kk);
	}//计算答案
	cout << ans << endl;
	cerr << "Memory:" << (&MS - &MT) / 1048576.0 << "MB Time:" << clock() << "ms" << endl;
	return 0;
}
```
::::

---

### 题解 2：题解：AT_abc454_g [ABC454G] Mode in the Subtree

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-04-19 10:40
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/xpnddxkn

题目给的伪随机生成器拉完了，最低位干脆简单地 $01$ 交替，数据只有前 $10^5$ 个节点所构成的子树强度靠谱，不知道有没有乱搞大师能一顿乱搞用极其暴力的方法通过此题。

我们先跑一遍 dfs 求出重儿子，然后再跑一遍 dfs 自底向上求出所有点 $v$ 的答案。

我们把重儿子的信息继承过来，轻儿子的信息暴力插入进去，边插入边维护最大值和最大值的出现次数，（dsu on tree 常识）注意清空不能 `memset` 或者 `f.assign(n + 1,0)` 要不然会 T 飞的。

然后这道题就做完啦！

警示后人：比赛的时候要把所有题都看一遍，**不要像我一样赛时没看赛后一眼秒了**。

[Code](https://atcoder.jp/contests/abc454/submissions/75099759)（~~温馨提示：用了 C++23 的语法，别学我~~）：

```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;
using u64 = unsigned long long;
using u32 = unsigned;

using i128 = __int128;
using u128 = unsigned __int128;

mt19937_64 mrand((u64)random_device{}() << 32 ^ random_device{}() ^
	chrono::high_resolution_clock::now().time_since_epoch().count());
template<class T = i64,class T2>T rnd(T l,T2 r){
return uniform_int_distribution<T>(l,r)(mrand);}

linear_congruential_engine<u32,1103515245U,12345U,1U << 31> rng;

int main (){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);

	int n,seed,m,F;
	cin >> n >> seed >> m >> F;

	rng.seed((seed - 12345U) * 4005161829U);
	vector<int> q(m + 1),p(n + 1),d(m + 1),c(n + 1);
	vector<vector<int>> a(n + 1);

	for (int i = 2;i <= m;i++)
		cin >> q[i];

	for (int i = 2;i <= n;i++)
		if (i <= m)
			p[i] = q[i];
		else
			p[i] = rng() % (i - 1) + 1;

	for (int i = 2;i <= n;i++)
		a[p[i]].push_back(i);

	for (int i = 1;i <= m;i++)
		cin >> d[i];

	for (int i = 1;i <= n;i++)
		if (i <= m)
			c[i] = d[i];
		else
			c[i] = rng() % F + 1;

	vector<int> f(n + 1),sz(n + 1),hson(n + 1),ans1(n + 1),ans2(n + 1),seq;
	int ma = 0,cnt = 0;

	auto dfs = [&](this auto &&self,int x,int y) -> void {
		sz[x] = 1;

		for (auto i:a[x])
			if (i != y)
				self(i,x),
				sz[x] += sz[i],
				hson[x] = max(hson[x],i,[&](int x,int y){return sz[x] < sz[y];});
	};

	dfs(1,0);

	auto dfs2 = [&](this auto &&self,int x,int y) -> void {
		int len = seq.size();
		seq.push_back(x);

		if (!hson[x]){
			ans1[x] = ans2[x] = 1;
			if (y > -1)
				f[c[x]]++,ma = cnt = 1;
			return ;
		}

		for (auto i:a[x]) if (i != abs(y)&&i != hson[x]) self(i,-x);
		int len2 = seq.size();

		self(hson[x],x);

		for (int i = len;i < len2;i++){
//			cout << x << ' ' << seq[i] << ' ' << c[seq[i]] << ' ' << f[c[seq[i]]] << '\n';
			if (ma < ++f[c[seq[i]]])
				ma = f[c[seq[i]]],cnt = 0;
			cnt += (ma == f[c[seq[i]]]);
		}

		ans1[x] = ma,ans2[x] = cnt;

		if (y < 0){
			int len3 = seq.size();

			for (int i = len;i < len3;i++)
				f[c[seq[i]]]--;
			ma = cnt = 0;
		}
	};

	dfs2(1,0);
	int ans = 0;

	for (int i = 1;i <= n;i++)
		ans = (ans + (ans1[i] ^ i) * 1LL * (ans2[i] ^ i)) % 998244353;
	cout << ans;
//		cout << ans1[i] << ' ' << ans2[i] << '\n';
}
```

---

### 题解 3：题解：AT_abc454_g [ABC454G] Mode in the Subtree

- 作者：Shellchen（UID 935896）
- 发布时间：2026-04-19 18:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jjvbtwfr

ABC 还出树上启发式合并板子？？？

虽然但是这是板子所以算法流程我大概说一下。

先考虑暴力做法：遍历每个结点，将其子树内所有的数放入一个桶内，每次增加的时候更新最大值与出现次数即可。这个应该是容易实现的。

但是发现，这个做法复杂度是子树大小之和的，可以卡到 $O(n^2)$。显然这是不行的。

注意到，每个结点会被插入很多次，每插入一次还要把它删掉，防止影响其它结点。那么有没有办法减少它的插入次数呢？

接下来就是人类智慧了：定义一个结点的重儿子为它子树大小最大的儿子。按 DFS 序遍历所有结点，重儿子最后一个遍历，就不需要清空重儿子了！

看起来只是一个微不足道的优化，但它竟然能把总复杂度优化至 $O(n \log n)$！！！

怎么证呢？其实这个东西一般都是可以不加证明使用的。如果真的想看可以打开这个折叠框。
::::info[证明]
引理：设一个结点到其重儿子的边为重边，其他边为轻边，则任一结点到根的路径上至多有 $O(\log n)$ 条轻边。
:::info[引理证明]
很明显，一个结点到父亲的边如果是轻边，那么父亲的子树大小至少是该结点的两倍。于是每走一条，子树大小就至少扩大一倍，于是至多 $O(\log n)$ 条轻边。
:::
接着发现，一个节点上面每有一条轻边，它就会在遍历到那条轻边的上端的时候被清空一次。所以每个结点最多被插入 $O(\log n)$ 次，总复杂度 $O(n \log n)$。
::::
于是完结撒花。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define lowbit(x) ((x)&(-(x)))
const int N=2.5e6+10,mod=998244353;
vector<int>adj[N];
int siz[N],hs[N],v[N],cs[N],x[N];
int mx,c;
int mm[N],k[N];
void init(int u,int fa)
{
	siz[u]=1;
	for(auto v:adj[u])
	{
		if(v==fa) continue;
		init(v,u);
		siz[u]+=siz[v];
		if(siz[v]>siz[hs[u]]) hs[u]=v;
	}
	if(hs[u]) v[hs[u]]=1;
}
void clear(int u,int fa)
{
	cs[x[u]]--;
	for(auto v:adj[u])
	{
		if(v==fa) continue;
		clear(v,u);
	}
}
void dfs1(int u,int fa,int rp)
{
	cs[x[u]]++;
	if(cs[x[u]]>mx)
	{
		mx=cs[x[u]];
		c=1;
	}
	else if(cs[x[u]]==mx) c++;
	for(auto v:adj[u])
	{
		if(v==fa||v==rp) continue;
		dfs1(v,u,rp);
	}
}
void dfs2(int u,int fa)
{
	for(auto v:adj[u])
	{
		if(v==fa||v==hs[u]) continue;
		dfs2(v,u);
		clear(v,u);
		mx=c=0;
	}
	if(hs[u]) dfs2(hs[u],u);
	dfs1(u,fa,hs[u]);
	mm[u]=mx,k[u]=c;
}
int q[N],d[N];
int n,seed,m,f;
int state;
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>seed>>m>>f;
	state=seed; 
	for(int i=2;i<=m;i++) cin>>q[i];
	for(int i=1;i<=m;i++) cin>>d[i];
	for(int i=2;i<=n;i++)
	{
		int p;
		if(i<=m) p=q[i];
		else
		{
			p=state%(i-1)+1;
			state=(state*1103515245+12345)%(1ll<<31);
		}
		adj[i].push_back(p);
		adj[p].push_back(i);
	}
	for(int i=1;i<=n;i++)
	{
		if(i<=m) x[i]=d[i];
		else
		{
			x[i]=state%f+1;
			state=(state*1103515245+12345)%(1ll<<31);
		}
	}
	init(1,0);
	dfs2(1,0);
	int ans=0;
	for(int i=1;i<=n;i++) ans=(ans+(mm[i]^i)*(k[i]^i)%mod)%mod;
	cout<<ans;
	return 0;
}
```
:::

---

### 题解 4：已严肃完成今日被ABC454G逆天数据范围和数据生成器吓哭大学习

- 作者：hlw7902（UID 970712）
- 发布时间：2026-04-19 16:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/w2xp8l3r

[题目](https://www.luogu.com.cn/problem/AT_abc454_g)[传送门](https://atcoder.jp/contests/abc454/tasks/abc454_g)
### 前言
你 AT 史上输入最神秘的 G 题。

本题可以使用线段树合并、树上启发式合并（Dsu on Tree）等多种算法求解。这里提供一种树上启发式合并做法。
### 题意
给定一棵树，每个点有颜色。对于每个点，求出以它为根的子树中，点的某个颜色出现次数的最大值，以及取到该最大值的颜色种数。
### 分析
$N\le 2.5\times 10^6$，暴力统计的时间复杂度为 $\Omicron(N^2)$。考虑优化。注意到，统计一棵子树的过程可以看做把多棵子树**合并**在一起，所以可以使用**树上启发式合并**来将时间复杂度优化至 $\Omicron(N\log N)$。

具体地，先预处理出每个点的重儿子 $son_u$，并准备一个桶 $cnt$ 记录颜色出现次数。统计时的操作可以归纳为三次遍历：
- 先遍历所有轻儿子，遍历完后**清空**其子树。
- 再遍历重儿子，并**不清空**其子树，且将其答案上传至当前点作为初始答案。
- 再遍历所有轻儿子，统计答案，并**不清空**其子树。

三次遍历结束后，桶中维护的信息恰好为以当前点为根的子树中所有颜色的出现次数，所以就可以通过 DFS 实现了。
### 时间复杂度
由于操作时不清空重儿子为根的子树，复杂度被优化至 $\Omicron(N\log N)$，可以通过。实测运行时间为 $2236$ 毫秒。
### AC Code
```cpp
#include<bits/stdc++.h>
#define int long long
/*你干嘛哈哈哎呦
逸一时，误一世，逸久逸久罢已龄
↑防伪标识*/
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
const int N=2500010,bg=(1ll<<31);
int n,maki,m,p[N],ff,a[N],q[N],d[N],mx[N],fin,tim[N],cnt[N],son[N];
int siz[N];
vector<int> vec[N];
void pr(int u){
	siz[u]=1;
	for(int i:vec[u]){
		pr(i);
		siz[u]+=siz[i];
		if(siz[i]>siz[son[u]])son[u]=i;
	}
}void del(int u){
	cnt[a[u]]--;
	for(int i:vec[u])del(i);
}void calc(int u,int rt){
	cnt[a[u]]++; 
	if(cnt[a[u]]>mx[rt])tim[rt]=1,mx[rt]=cnt[a[u]];
	else if(cnt[a[u]]==mx[rt])tim[rt]++;
	for(int i:vec[u])calc(i,rt);
}void go(int u){
	for(int i:vec[u]){//第一次遍历 
		if(i==son[u])continue;
		go(i);del(i);
	}
	if(son[u])go(son[u]),tim[u]=tim[son[u]],mx[u]=mx[son[u]];//第二次遍历 
	cnt[a[u]]++;
	if(cnt[a[u]]>mx[u])tim[u]=1,mx[u]=cnt[a[u]];
	else if(cnt[a[u]]==mx[u])tim[u]++;
	for(int i:vec[u]){//第三次遍历 
		if(i==son[u])continue;
		calc(i,u);
	}
	fin=(fin+(mx[u]^u)*(tim[u]^u))%998244353;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>maki>>m>>ff;
	for(int i=2;i<=m;i++)cin>>q[i];
	for(int i=1;i<=m;i++)cin>>d[i];
	for(int i=2;i<=n;i++){
		if(i<=m)p[i]=q[i];
		else{
			p[i]=(maki%(i-1))+1;
			maki=(maki*1103515245ll+12345ll)%bg;
		}
	}
	for(int i=1;i<=n;i++){
		if(i<=m)a[i]=d[i];
		else{
			a[i]=(maki%ff)+1;
			maki=(maki*1103515245ll+12345ll)%bg;
		}
	}
	for(int i=2;i<=n;i++){
		vec[p[i]].push_back(i);
	}
	pr(1);
	go(1);
	cout<<fin<<"\n";
	return 0;
}
```

---

### 题解 5：题解：AT_abc454_g [ABC454G] Mode in the Subtree

- 作者：AnotherDream（UID 1208546）
- 发布时间：2026-04-19 15:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3zwjhio4

## 题意简述
一个树，每个节点都有颜色，问你每个子树中一种颜色的出现次数的最大值和最大值的个数。
## 思路
子树统计颜色显然的 dsu on tree，先求出轻重儿子，对于一个点，先处理轻儿子，不保留贡献，再处理重儿子，保留贡献，最后处理该子树。

至于维护最大很简单，如果一个颜色出现次数是 $x$，就将 $1$ 到 $x$ 全都加上 $1$，这样最大值就是最后一个非 $0$ 位置，因为是每次加或减一个颜色，所以答案只会变化 $1$。

## 代码
``` cpp
#include <bits/stdc++.h>
using namespace std;
#define endl '\n'
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
#define int long long
const int P = 998244353; 
const int Mod = (1ll << 31);
const int Base = 33331;
#ifdef int
const int INF = 0x3f3f3f3f3f3f3f3f;
#else
const int INF = 0x3f3f3f3f;
#endif
const int N = 2.5e6 + 10, M = 1e6 + 10;
int p[N],q[N],c[N],d[N],state,n,m,seed,F,ans,son[N],siz[N],id[N],idx,to[N],tong[N],cnt[N],res;
vector<int> g[N];
inline void add(int col) {//添加一个颜色
	cnt[++tong[col]]++;
	if(cnt[res+1]) res++;
}
inline void del(int col) {//删去一个颜色
	cnt[tong[col]]--;
	tong[col]--;
	if(!cnt[res]) res--;
}
void dfs(int u) {
	id[u]=++idx,siz[u]=1,to[id[u]]=u;
	for(int v:g[u]) {
		dfs(v);
		siz[u]+=siz[v];	
		if(siz[v]>siz[son[u]]) son[u]=v;//找重儿子
	}
}
void solve(int u,bool flg) {//flg代表当前是轻儿子还是重儿子
	for(int v:g[u]) {
		if(v!=son[u]) solve(v,0);
	}
	if(son[u]) solve(son[u],1);
	for(int v:g[u]) {
		if(v!=son[u]) for(int i=id[v];i<=id[v]+siz[v]-1;i++) add(c[to[i]]);
	}
	add(c[u]);
	ans+=(res^u)*(cnt[res]^u)%P;
	ans%=P;
	if(!flg) for(int i=id[u];i<=id[u]+siz[u]-1;i++) del(c[to[i]]);//轻儿子不保留贡献
} 
signed main() {
	fst;
	cin>>n>>seed>>m>>F;//处理输入
	for(int i=2;i<=m;i++) cin>>q[i];
	for(int i=1;i<=m;i++) cin>>d[i];
	state=seed;
	for(int i=2;i<=n;i++) {
		if(i<=m) p[i]=q[i];
		else {
			p[i]=state%(i-1)+1;
			state=(state*1103515245ll+12345ll)%Mod;
		}
		g[p[i]].push_back(i);
	}
	for(int i=1;i<=n;i++) {
		if(i<=m) c[i]=d[i];
		else {
			c[i]=state%F+1;
			state=(state*1103515245ll+12345ll)%Mod;
		}
	}
	dfs(1);
	solve(1,0);
	cout<<ans<<endl;
	return 0;
}

```

---

### 题解 6：题解：AT_abc454_g [ABC454G] Mode in the Subtree

- 作者：OTn53（UID 658198）
- 发布时间：2026-04-19 14:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/70ztvb9i

考虑使用 dsu on tree，相当于就是将原树重剖，然后继承重儿子的信息，将轻儿子的信息暴力插入与删除。

相当于这题的难点在于如何动态维护插入或删除一个元素，我们发现插入和删除的只会使我们出现次数的最大值增大或减小 $1$，那么直接用一个维护元素出现个数和元素出现个数的个数的桶即可。

具体的可以看代码。

```cpp
#include<bits/stdc++.h>
#define int long long
#define double long double
using namespace std;
inline int read(){
	char c=getchar();
	int f=1,ans=0;
	while(c<48||c>57) f=(c==45?f=-1:1),c=getchar();
	while(c>=48&&c<=57) ans=(ans<<1)+(ans<<3)+(c^48),c=getchar();
	return ans*f;
}
const int N=2.5e6+10,mod1=2147483648,mod2=998244353;
int n,seed,m,f,q[N],d[N],ans,p[N],c[N];
vector<int>g[N];
int sz[N],dfn[N],son[N],mp1[N],mp2[N],cnt,nw[N];
void dfs(int u){sz[u]=1,dfn[u]=++cnt,nw[cnt]=u;for (auto v:g[u]){dfs(v);if (sz[son[u]]<sz[v]) son[u]=v;sz[u]+=sz[v];}}
int mx;
inline void add(int x){mp2[mp1[x]]--,mp1[x]++,mp2[mp1[x]]++;if (mp2[mx+1]) mx++;}
inline void del(int x){mp2[mp1[x]]--,mp1[x]--,mp2[mp1[x]]++;if (!mp2[mx]) mx--;}
void dfs(int u,bool kp){
	for (auto v:g[u]) if (v^son[u]) dfs(v,0);
	if (son[u]) dfs(son[u],1);
	for (auto v:g[u]) if (v^son[u]) for (int i=dfn[v];i<=dfn[v]+sz[v]-1;i++) add(c[nw[i]]);add(c[u]);
	ans=(ans+(u^mx)*(u^mp2[mx])%mod2)%mod2;
	if (!kp){for (int i=dfn[u];i<=dfn[u]+sz[u]-1;i++) del(c[nw[i]]);}
}
main(){
	n=read(),seed=read(),m=read(),f=read();
	for (int i=2;i<=m;i++) q[i]=read();
	for (int i=1;i<=m;i++) d[i]=read();
	for (int i=2;i<=n;i++){if (i<=m) p[i]=q[i];else p[i]=seed%(i-1)+1,seed=(seed*1103515245+12345)%mod1;}
	for (int i=1;i<=n;i++){if (i<=m) c[i]=d[i];else c[i]=seed%f+1,seed=(seed*1103515245+12345)%mod1;}
	for (int i=2;i<=n;i++) g[p[i]].push_back(i);
	dfs(1),dfs(1,0);
	cout <<ans<<endl;
    return 0;
}
```

---

### 题解 7：题解：AT_abc454_g [ABC454G] Mode in the Subtree

- 作者：dangerous_tDp（UID 800482）
- 发布时间：2026-04-19 12:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s19mkkxy

最烫解。

此题应该可以树剖后权值线段树维护子树颜色最值等，不过笔者没有进行实现。

可以想到 DSU on tree，题目给的 $p_i < i$ 支持我们非递归地找出每个点的重儿子和轻儿子，用 $cnt_i$ 记录颜色为 $i$ 的节点个数，$freq_i$ 记录多少种颜色恰好出现 $i$ 次，$maxfreq$ 表示当前出现次数的最大值，然后考虑如何维护。

单点操作是显然的，不再赘述。对于子树根节点 $u$，先递归处理其所有轻儿子再处理重儿子，然后加入其轻儿子并计算答案；最后若 $u$ 为轻儿子上则将子树 $u$ 删除，整体复杂度 $O(n \log n)$。

不过这样做还是太不优了（实则赛时饭堂），所以为了防止栈溢出，考虑使用显式栈和状态机来模拟递归过程（hyw?），用结构体 $Frame$ 记录当前状态（节点、轻/重儿子、当前为初始状态/已处理轻儿子/已处理重儿子）并在队列里模拟即可。

最终代码不包含任何显式递归，因而极其丑陋：

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int MN = 2.5e6 + 10, MOD = 998244353;
unsigned int seed;
int N, M, F, p[MN], c[MN], head[MN], to[MN], nxt[MN], ecnt, sz[MN], son[MN],
in[MN], out[MN], order[MN], timer, cnt[MN], freq[MN], maxfreq, ans_m[MN], ans_k[MN];
struct Frame{int v;bool keep;int state;};
inline void add_node(int v){
    int col = c[v], old = cnt[col], nw = old + 1;
    cnt[col] = nw, freq[old] -= (old > 0), freq[nw] ++;
    if (nw > maxfreq)maxfreq = nw;
}
inline void remove_node(int v){
    int col = c[v], old = cnt[col], nw = old - 1;
    cnt[col] = nw, freq[old] --, freq[nw] += (nw > 0);
    if (old == maxfreq && freq[old] == 0)maxfreq --;
}
signed main(){
    ios::sync_with_stdio(0), cin.tie(0),
    cin >> N >> seed >> M >> F;
    vector<int> q(M + 1), d(M + 1);
    for (int i = 2; i <= M; i ++)cin >> q[i];
    for (int i = 1; i <= M; i ++)cin >> d[i];
    uint64_t state = seed;
    for (int i = 2; i <= N; i ++)
        if (i <= M)p[i] = q[i];
        else p[i] = (state % (i - 1)) + 1,
            state = (state * 1103515245ULL + 12345ULL) & 0x7fffffff;
    for (int i = 1; i <= N; i ++)
        if (i <= M)c[i] = d[i];
        else c[i] = (state % F) + 1,
            state = (state * 1103515245ULL + 12345ULL) & 0x7fffffff;
    memset(head, -1, sizeof(head)), ecnt = 0;
    for (int i = 2; i <= N; i ++){
        int u = p[i], v = i;
        to[ecnt] = v, nxt[ecnt] = head[u], head[u] = ecnt ++;
    }
    for (int i = 1; i <= N; i ++)sz[i] = 1;
    for (int i = N; i >= 2; i --){//模拟递归找轻重儿子
        int par = p[i];
        sz[par] += sz[i];
        if (sz[i] > sz[son[par]])son[par] = i;
    }
    timer = 0;stack<int> stk;stk.push(1);
    while (!stk.empty()){//模拟递归记录 dfs 序
        int v = stk.top();stk.pop();
        if (v > 0){
            in[v] = ++ timer, order[timer] = v, stk.push(-v);
            for (int e = head[v]; e != -1; e = nxt[e])stk.push(to[e]);
        }else out[-v] = timer;
    }
    vector<Frame> st;
    st.push_back({1, true, 0});
    while (!st.empty()){//模拟递归进行 DSU
        Frame f = st.back();st.pop_back();
        int v = f.v, state = f.state;
        bool keep = f.keep;
        if (!state){
            st.push_back({v, keep, 1});
            for (int e = head[v]; e != -1; e = nxt[e])
                if (to[e] != son[v])st.push_back({to[e], 0, 0});
        }else if (state == 1){
            if (son[v])st.push_back({v, keep, 2}), st.push_back({son[v], 1, 0});
            else{
                add_node(v);
                for (int e = head[v], u; e != -1; e = nxt[e])
                    if ((u = to[e]) != son[v])
                    	for (int i = in[u]; i <= out[u]; i ++)add_node(order[i]);
                ans_m[v] = maxfreq, ans_k[v] = freq[maxfreq];
                if (!keep)
                    for (int i = in[v]; i <= out[v]; i ++)remove_node(order[i]);
            }
        }else{
            add_node(v);
            for (int e = head[v], u; e != -1; e = nxt[e])
                if ((u = to[e]) != son[v])
                	for (int i = in[u]; i <= out[u]; i ++)add_node(order[i]);
            ans_m[v] = maxfreq, ans_k[v] = freq[maxfreq];
            if (!keep)
                for (int i = in[v]; i <= out[v]; i ++)remove_node(order[i]);
        }
    }
    int res = 0;
    for (int i = 1; i <= N; i ++){//计算答案
        int mi = ans_m[i];
        int ki = ans_k[i];
        res = (res + ((mi ^ i) % MOD) * ((ki ^ i) % MOD)) % MOD;
    }return cout << res, 0;
}
```

---

