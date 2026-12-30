# AT_abc438_f [ABC438F] Sum of Mex

- 难度：提高+/省选−（difficulty=5）
- 标签：深度优先搜索 DFS, 最近公共祖先 LCA, 组合数学, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc438_f

## 题目描述

给你一棵有 $N$ 个顶点的树 $T$ 。顶点编号从 $0$ 到 $N-1$ ，第 $i$ 条边 $(1\le i\le N-1)$ 双向连接顶点 $u_i$ 和 $v_i$ 。(请注意，顶点编号以 $0$ 为索引，边编号以 $1$ 为索引）。

对于一对整数 $(i,j)$ 其中的 $0 \leq i,j < N$ ，定义 $f(i,j)$ 如下：

- 在树 $T$ 中，从顶点 $i$ 到顶点 $j$ 的路径中未包含的顶点中编号最小的顶点的顶点编号。
    - 这里，如果从顶点 $i$ 到顶点 $j$ 的路径包含了从顶点 $0$ 到顶点 $N-1$ 的所有顶点，则 $f(i,j)=N$ 。

请注意，树 $T$ 中从顶点 $i$ 到顶点 $j$ 的路径包括顶点 $i$ 和 $j$ 。

求  $\displaystyle \sum_{0\le i \le j < N} f(i,j)$ 的值。

## 输入格式

输入内容由标准输入法提供，格式如下

>$N\\$
$u_1$ $v_1\\$
$u_2$ $v_2\\$
$\vdots\\$
$u_{N-1}$ $v_{N-1}$

## 输出格式

输出 $\displaystyle \sum_{0\le i \le j < N} f(i,j)$ 的值。

## 样例

### 样例输入 #1

```text
2
0 1
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
5
0 1
0 2
2 3
2 4
```

### 样例输出 #2

```text
16
```

### 样例输入 #3

```text
7
1 4
2 6
0 5
0 3
2 5
1 5
```

### 样例输出 #3

```text
16
```

## 提示

#### 数据范围
- $2\le N\le 2\times 10^5$。
- $0\le u_i <  v_i < N$。
- 输入的图形是一棵树。
- 所有输入值均为整数。
#### 样例解释
##### 样例 1 解释

我们得到 $f(0,0)=1,f(0,1)=2,f(1,1)=0$ 。因此，输出 $1+2+0=3$ 。

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_abc438_f [ABC438F] Sum of Mex

- 作者：Statax（UID 1113126）
- 发布时间：2025-12-28 10:29
- 点赞：20
- 原文链接：https://www.luogu.com.cn/article/14r8s76q

## 题解

trick 有计算 $f(x)$ 表示 $\text{mex} = x$ 的路径个数，那么答案就等于 $\sum f(x) \times x$。

发现不好算，因为要计算 $f(x)$ 需要算出包含 $0 \sim x-1$ 而**不**包含 $x$ 的路径个数。（至少我不会算）

重新刻画一下，定义 $g(x)$ 表示 $\text{mex} \ge x$ 的路径个数，答案就等于 $\sum g(x)$。

先定义 $0$ 为根节点，我们算出 $g(0)$，可以补集转换为所有路径减去不经过根的路径个数。（路径指的都是简单路径）

然后递推求解，假设我们已经维护了经过 $0\sim x-1$ 的路径的左右端点，考虑加上 $x$：

如果 $x$ 已经在路径上，那么 $g(x) = g(x-1)$。
  
否则我们就暴力往上跳直到跳到路径上某个点。

如果跳到的是路径上的端点，就将该端点到 $x$ 间的点都加进维护路径里，然后把端点设为 $x$。

如果跳到的是非端点，显然不存在这样的路径，那就直接结束。

然后得到两个端点后我们乘法原理子树大小相乘便是 $g(x)$，注意一个端点是 $0$ 的情况要特判。

时间复杂度 $O(n)$。

## 代码

```cpp
void dfs(int u, int f) {
	fa[u] = f, sz[u] = 1;
	for (auto v : g[u]) {
		if (v == f) continue;
		dfs(v, u);
		sz[u] += sz[v];
		if (u == 0) {
			ans -= 1ll * sz[v] * (sz[v] + 1) / 2;
		}
	}	
}

signed main () {
	ios::sync_with_stdio (0);
	cin.tie (0);
	cin >> n;
	for (int i = 1, u, v; i < n; ++i) {
		cin >> u >> v;
		g[u].eb (v);
		g[v].eb (u);
	}
	ans = 1ll * n * (n + 1) / 2;
	dfs(0, -1);
	vis[0] = 1;
	int x, y, u = 0, v = 0;
	for (int i = 1; i < n; ++i) {
		if (vis[i]) {
			ans += cnt;
		} else {
			cnt = 0, x = i, y = fa[i];
			vis[i] = 1;
			while (!vis[y]) {
				vis[y] = 1;
				y = fa[y], x = fa[x];
			}
			if (y != u && y != v) {
				break;
			} else if (y == u) {
				u = i;
			} else if (y == v) {
				v = i;
			} 
			if (y == 0) 
				sz[y] -= sz[x];
			cnt = 1ll * sz[u] * sz[v];
			ans += cnt;
		}
		cout << i << '\n';
	}
	cout << ans << '\n';
	return 0;
}
```

---

### 题解 2：题解：AT_abc438_f Sum of Mex

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-12-28 19:49
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/e4mzbern

你说得对，但是 [CF1527D](https://www.luogu.com.cn/problem/CF1527D)……

---

假设 $0$ 是树根。

首先我们定义标准路径是 $(0,0)$，所有包含标准路径的路径其 $\text{mex}$ 都不小于标准路径的 $\text{mex}$。

初始时的标准路径的 $\text{mex}$ 是 $1$，而且左右端点都在根上。

考虑将标准路径的 $\text{mex}$ 增大。

我们选择原路径的一个端点，往其子树里探查编号为 $\text{mex}$ 的点，然后不断向下扩展直到这个点成为端点。

简单路径不能有重复点，所以端点只能往下面子树里跑。

于是我们得到了新的标准路径。

根据上文，两个端点左右扩展的所有得到的点对其 $\text{mex}$ 均不小于当前 $\text{mex}$。

然后答案其实就是对于每一个 $\text{mex}$ 的标准路径，根据其算出的点对数量的和。

容易发现一条路径将被统计 $\text{mex}$ 次，所以根据统计次数来计算是对的。

那么求出每个点的子树大小以及不包含自身的子树内最小值，模拟上述扩展过程并计算点对数量就做完了。

注意扩展过程中的点要打标记，打了标记的就不需要再探查了。

如果没打标记端点又扩展不到，那么就不可能拉进路径里了。所以 $\text{mex}$ 不可能再增大，直接返回答案即可。

思路简单，唯一的难点就在于不要写挂。

警惕左右端点指针的不明移动，以及时间复杂度的退化。

下面这份代码写的很丑，本来会退化成 $O(n^2)$ 的，我加了个剪枝跑过去了，不知道为啥。

deepseek 说剪枝完卡满了只有 $O(n\log n)$，不懂。

不过可以预处理每个点往下探查的方向（显然得是最小的那个），于是可以做到线性。

懒得改了凑合着看吧。

```cpp
#include<bits/stdc++.h>
#define mod 998244353
#define int long long
using namespace std;
vector<int>ve[200005];
int mn[200005];
bool vis[200005];
int sz[200005];
int fa[200005];
void dfs(int x,int fath){
    fa[x]=fath;
    sz[x]=1;
    for(int i=0;i<ve[x].size();i++){
        if(ve[x][i]==fath)continue;
        dfs(ve[x][i],x);
        if(mn[x]==0)mn[x]=ve[x][i];
        mn[x]=min(mn[x],ve[x][i]);
        if(mn[ve[x][i]]!=0)
        mn[x]=min(mn[x],mn[ve[x][i]]);
        sz[x]+=sz[ve[x][i]];
    }
}
int l=0,r=0;
int ans=0;
int flc;
void fd(int x,int op,int &fuck){
    vis[x]=1;
    for(int i=0;i<ve[x].size();i++){
        if(ve[x][i]==fa[x])continue;
        if(mn[ve[x][i]]==op){
            fd(ve[x][i],op,fuck);
            if(x==0)flc=sz[ve[x][i]];
            return;
        }
        if(ve[x][i]==op){
            fuck=ve[x][i];
            vis[ve[x][i]]=1;
            if(x==0)flc=sz[ve[x][i]];
            return;
        }
    }
}
void solve(){
    int n;
    cin>>n;
    for(int i=1;i<n;i++){
        int u,v;
        cin>>u>>v;
        ve[u].push_back(v);
        ve[v].push_back(u);
    }
    dfs(0,-1);
    for(int i=0;i<ve[0].size();i++)
    ans+=(sz[ve[0][i]])*(n-sz[ve[0][i]]-1);
    ans/=2;
    ans+=n;
    vis[0]=1;
    for(int i=1;i<n;i++){
        bool fin=0;
        if(vis[i])goto qwq;
        for(int j=0;j<ve[r].size()&&mn[r]==i;j++)
        if(mn[ve[r][j]]==i){
            fd(r,i,r);
            fin=1;
            break;
        }else if(ve[r][j]==i){
            if(r==0)flc=sz[i];
            fin=1;
            vis[ve[r][j]]=1;
            r=i;
            break;
        }
        for(int j=0;j<ve[l].size()&&fin==0&&mn[l]<=i;j++)
        if(mn[ve[l][j]]==i){
            fd(l,i,l);
            fin=1;
            break;
        }else if(ve[l][j]==i){
            fin=1;
            vis[ve[l][j]]=1;
            l=i;
            break;
        }
        if(!fin)break;
        qwq:
        int awa=0;
        if(l==0)awa+=(n-flc)*sz[r];
        else awa+=sz[l]*sz[r];
        ans+=awa;
    }
    cout<<ans;
}
signed main(){
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
//「要对女性的身体做这种事实在不太好意思啊。」
// 话语刚落──

//「那你把我们当什么了！」

// 缇亚忒把手上的枕头当炮弹丢出去，直接命中他的脸。
```

---

:::info[abc 倒开笑传]

![](https://cdn.luogu.com.cn/upload/image_hosting/0o36a5nz.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/9ail2gl3.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/gwvw7oyd.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/f43op9j6.png)

警钟长鸣。

:::

---

### 题解 3：题解：AT_abc438_f [ABC438F] Sum of Mex

- 作者：Tomwsc（UID 1418967）
- 发布时间：2025-12-28 10:06
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/vlq7vcug

## 思路

套路地，把 $\operatorname{mex}(u, v)$ 拆成 $\min\limits_{i\notin (u, v)}\{i\}$。即一条链上的 $\operatorname{mex}(u, v)$ 等于不在这条链上的点的编号的最小值。这启发我们对每个点拆贡献，计算一下什么情况它会成为非链上的点的最小值。

显然，如果当前计算到点 $x$，那么 $1\sim x-1$ 这些点都必须在被选中的链中且该链不包含 $x$，如果这些点构不成一条链，那么贡献直接就为 $0$ 了。否则，需要计算有多少种可能的链，这个东西只需要找出链的两个端点的子树的大小，然后相乘即可，不过链不能包含点 $x$，所以要把以 $x$ 为根的子树的大小减掉。然后点 $x$ 便也需要加入到链中，因为 $0$ 号节点为根节点，所以可以直接不断地跳 $father$ 来实现。把跳 $father$ 时经过的点也标记一下，它们已经在链内，所以必然没有贡献了。

注意要特判一下 $\operatorname{mex}(u, v)=1$ 的情况。这样的时间复杂度均摊 $O(n)$。

## 代码

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

constexpr ll inf = (1ll << 62);
constexpr int N = 2e5 + 10;

int n;
vector<ll> f(N), sz(N);
bitset<N> flag;
vector<vector<int>> G(N);

void dfs(int u, int fa) {
	f[u] = fa;
	sz[u] = 1;
	for (auto v : G[u]) {
		if (v == fa) continue;
		dfs(v, u);
		sz[u] += sz[v];
	}
}

void solve() {
	cin >> n;
	for (int i = 1; i < n; i++) {
		int u, v;
		cin >> u >> v;
		G[u].push_back(v);
		G[v].push_back(u);
	}
	dfs(0, -1);
	flag[0] = true;
	int l, r;
	ll ans = 0;
	l = r = 0;
	bool ok = false;
	for (int i = 1; i < n; i++) {
		if (flag[i]) continue;
		int u = i, lst;
		while (!flag[u]) {
			flag[u] = true;
			lst = u;
			u = f[u];
		}
		if (l == r) {
			ll cur = 1;
			for (auto j : G[l]) {
				if (j == lst) {
					ans += cur * (sz[j] - sz[i]) * i;
					cur += sz[j] - sz[i];
					continue;
				}
				ans += cur * sz[j] * i;
				cur += sz[j];
			}
			ans += i;
			sz[l] -= sz[lst];
			l = i;
			continue;
		}
		if (l == u) {
			ans += (sz[l] - sz[i]) * sz[r] * i;
			l = i;
		} else if (r == u) {
			ans += sz[l] * (sz[r] - sz[i]) * i;
			r = i;
		} else {
			ans += sz[l] * sz[r] * i;
			ok = true;
			break;
		}
	}
	if (!ok) ans += n;
	cout << ans << "\n";
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int t = 1;
	// cin >> t;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 4：【贡献法、树上倍增、MEX、分类讨论】ABC438F

- 作者：WanderOvO（UID 158879）
- 发布时间：2025-12-27 23:01
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/l20vk4lt

# 【贡献法、树上倍增、MEX、分类讨论】ABC438F

> fix 了一个笔误: 将 $f(i, j) \ge k - 1$ 改成了 $f(i, j) \ge k + 1$，用 $f(i, j) \ge k$ 的对数减去 $f(i, j) \ge k + 1$ 的对数才是 $f(i, j) = k$ 的对数。

[原题链接](https://atcoder.jp/contests/abc438/tasks/abc438_f)

## 题意

给你一棵有 $N$ 个顶点的树 $T$ 。顶点编号从 $0$ 到 $N-1$ ， 第 $i$  条边 $(1\le i\le N-1)$ 双向连接顶点 $u_i$ 和 $v_i$ ，注意点从 0 开始编号。

对于一对整数 $(i,j)$ ， $0 \leq i,j \lt N$ ，定义 $f(i,j)$ 如下：

- 在树 $T$ 中，从顶点 $i$ 到顶点 $j$ 的路径上**未包含**的顶点中编号最小的顶点的顶点编号。
    - 在这里，如果从顶点 $i$ 到顶点 $j$ 的路径包含了从顶点 $0$ 到顶点 $N-1$ 的所有顶点，则设为 $f(i,j)=N$ 。

请注意，树 $T$ 中从顶点 $i$ 到顶点 $j$ 的路径包括顶点 $i$ 和 $j$ 。

求 $\sum_{0\le i \le j \lt N} f(i,j)$ 的值。

## 思路

赛时猛干 1 小时才过，被树论做局了。

### 待求式转化

这种题一般要用贡献法才能高效解决，所以很自然的考虑某个编号 $k$ 贡献了多少次，这就需要我们统计 $f(i, j) = k$ 的点对数量。一条路径上的点的编号的 $mex$ 恰好等于 $k$，当且仅当这条路径上必须出现 $0$ 到 $k - 1$ 之间的每个编号，并且 $k$ 不能出现在这上面。这个不包含 $k$ 很恶心，我想了一会儿感觉不太会处理。

这时可能会想到前缀和，把统计 $f(i, j) = k$ 的点对数量，改成统计 $f(i, j) \ge k$ 的点对数量，这样只要知道 $f(i, j) \ge k + 1$ 和 $f(i, j) \ge k$ 分别的点对数，后者减去前者其实就是恰好等于 $k$ 的了。并且，统计 $f(i, j) \ge k$ 的点对，只需要满足 $0$ 到 $k - 1$ 必须在 $i$ 到 $j$ 的路径上就行，这个相对来说容易一些。

不妨记 $c(k)$ 表示 $f(i, j) \ge k$ 的点对数量，则可以对待求式做一个变形：
$$
\sum_{0\le i \le j \lt N} f(i,j) = \sum_{k = 0}^{n}k\times (c(k) - c(k + 1))
$$
我们展开写一下，会发现：
$$
\sum_{k = 0}^{n}k\times (c(k) - c(k + 1)) = c(0) - c(1) + 2\times(c(1) - c(2)) + 3 \times (c(2) - c(3))... + n \times (c(n) - c(n + 1))\\
= c(0) + c(1) + ... + c(n) - n \times c(n + 1)
$$
而 $c(n + 1) = 0$，所以原题其实就是要求：
$$
\sum_{k = 0}^nc(k)
$$

### 维护经过 0 到 k - 1 的路径两端

在求某个 $c(k)$ 之前，我们首先需要看一下能覆盖 $0$ 到 $k - 1$ 这些点的路径的情况：

- 如果 $0$ 到 $k - 1$ 这些点恰好同时在树的某条链上，并且这个链的两端 $u$ 和 $v$ 也都在 $[0, k - 1]$ 范围内，则这时说明存在 $f(i, j) \ge k$ 的点对，点对个数就是 $u$ 那端的部分的大小，乘以 $v$ 那端的部分的大小，即图中的 $cnt_1 \times cnt_2$。
  ![](https://cdn.luogu.com.cn/upload/image_hosting/u3vmzydf.png)
- 如果不存在一条链，使得 $0$ 到 $k - 1$ 都在这条链上，说明必须是一个分叉的结构才能覆盖这些点，也就说明了不存在 $f(i, j) \ge k$ 的点对了，自然也不用往后看更大的 $k$ 了。

那么，如何维护能覆盖 $0$ 到 $k - 1$ 这些点的链的两端呢？假设 $0$ 到 $k - 2$ 在某条链上，链两端的点是 $u$ 和 $v$，现在考虑加入 $k - 1$ 后如何维护。这个需要分情况讨论：

- 如果 $k - 1$ 在 $u$ 到 $v$ 的路径上，则链不变。这个事情可以使用距离去判断，只要 $dist(u, k - 1) + dist(k - 1, v) = dist(u, v)$，则说明 $k - 1$ 在 $u$ 到 $v$ 的路径上。
- 如果 $k - 1$ 不在 $u$ 到 $v$ 的路径上，则要考虑 $k - 1$ 是在 $u$ 那边（黄圈里），还是在 $v$ 那边（红圈里），或者是在其他地方（中间蓝圈里）：
  ![](https://cdn.luogu.com.cn/upload/image_hosting/az7a15me.png)
  - 如果 $k - 1$ 在 $u$ 那边（黄圈里），那么显然存在 $k - 1$ 到 $u$ 这条路径，再拼上从 $u$ 到 $v$ 的路径，这样得到一个新的链，其两端是 $k - 1$ 和 $v$，这条链上包含 $0$ 到 $k - 1$ 的所有点，我们应该把 $u$ 更新成 $k - 1$。换句话说，**此时 $u$ 在 $k - 1$ 到 $v$ 这条链上**，我们可以用 $dist(k - 1, u) + dist(u, v) = dist(k - 1, v)$ 去判断。
  - 如果 $k - 1$ 在 $v$ 那边（红圈里），和上一种情况是类似的，不再赘述。
  - 否则，就是在蓝圈里，说明一条链覆盖不了 $0$ 到 $k - 1$ 这些点了。

### 计数

好，现在我们会维护链的两端 $u$ 和 $v$ 了，但具体在算上面提到的点对数 $cnt_1 \times cnt_2$ 时，应该怎么计数？我们继续进行分类讨论：

- 如果 $u$ 是 $v$ 的祖先，则如下图所示，我们需要求 $u$ 的能走到 $v$ 的那个直接儿子 $t$，那么 $cnt_2 = size_v$，$cnt_1 = n - size_t$，其中 $size_v$ 指的是以 $0$ 为树根时，$v$ 子树的大小。$t$ 怎么找呢？其实 $t$ 就是 $v$ 的 $depth_v - depth_u - 1$ 级祖先，倍增找就行了
  ![](https://cdn.luogu.com.cn/upload/image_hosting/1d9fbg7r.png)
- 如果 $v$ 是 $u$ 的祖先，和上一种情况类似，不再赘述。
- 如果 $u$ 和 $v$ 的 $LCA$ 是 $anc$，则如图所示，其实点对数就是 $size_u \times size_v$ 了。

![](https://cdn.luogu.com.cn/upload/image_hosting/1tt970wd.png)

对于 $u = v = 0$ 的初始情况，还需要特判一下这种情况的点对数。其实就是所有点对数减去不经过 $0$ 的点对数，而不经过 $0$ 的点对数，就是 $0$ 的孩子的子树内部选两个点。

## 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;

const int N = 2e5 + 10; 
const int M = 20;
const int MOD1 = 1e9 + 7;
const int MOD2 = 998244353;
const int INF = 0x3f3f3f3f;
const LL INFLL = 0x3f3f3f3f3f3f3f3fLL;
const double eps = 1e-6;

int fa[N][M];
int n, lg[N], depth[N];
LL sz[N];
vector<vector<int>> e(N);

// 倍增 LCA 预处理
void pre(int u, int f, int d) {
    depth[u] = d;
    fa[u][0] = f;
    for (int i = 1; i <= lg[d]; i++) {
        if (fa[u][i - 1] != -1) {
            fa[u][i] = fa[fa[u][i - 1]][i - 1];
        } else {
            fa[u][i] = -1;
        }
    }

    sz[u] = 1;

    for (auto v : e[u]) {
        if (v != f) {
            pre(v, u, d + 1);
            sz[u] += sz[v];
        }
    }
}

int lca(int x, int y) {
    if (depth[x] < depth[y]) {
        swap(x, y);
    }

    while (depth[x] > depth[y]) {
        x = fa[x][lg[depth[x] - depth[y]]];
    }

    if (x == y) {
        return x;
    }

    for (int i = lg[depth[x]]; i >= 0; i--) {
        if (fa[x][i] != fa[y][i]) {
            x = fa[x][i];
            y = fa[y][i];
        }
    }
    return fa[x][0];
}

// 倍增找 x 的 k 级祖先
int get_kth_anc(int x, int k) {
    for (int i = M - 1; i >= 0; i--) {
        if ((k >> i) & 1) {
            x = fa[x][i];
        }
    }
    return x;
}

// 求 x 和 y 在树上的距离
LL get_dist(int x, int y) {
    int anc = lca(x, y);
    return depth[x] + depth[y] - 2 * depth[anc];
}

// 判断 cur 点是否在 u 到 v 的路径上
bool exist(int u, int v, int cur) {
    return get_dist(u, v) == get_dist(u, cur) + get_dist(cur, v);
}

LL C(LL n) {
    return n * (n + 1) / 2;
}

// 计算 u 这边的点乘以 v 这边的点的对数
LL calc(int u, int v) {
    int anc = lca(u, v);
    if (u == v) {
        // 初始情况，需要减去 0 的所有孩子 t 为根的子树内部两两组合的对数
        assert(u == 0);
        LL res = C(n);
        for (auto t : e[0]) {
            if (t != -1) {
                res -= C(sz[t]);
            }
        }
        return res;
    } else {
        if (anc == u) {
            // u 是 v 的祖先
            int d = depth[v] - depth[u] - 1;
            int t = get_kth_anc(v, d);
            return sz[v] * (n - sz[t]);
        } else if (anc == v) {
            int d = depth[u] - depth[v] - 1;
            int t = get_kth_anc(u, d);
            return sz[u] * (n - sz[t]);
        } else {
            return sz[u] * sz[v];
        }
    }
}

void solve() {
    cin >> n;
    for (int i = 1; i < n; i++) {
        int u, v;
        cin >> u >> v;
        e[u].push_back(v);
        e[v].push_back(u);
    }

    for (int i = 2; i <= n; i++) {
        lg[i] = lg[i / 2] + 1;
    }

    pre(0, -1, 1);

    int u = 0, v = 0;
    // 先把只有一个点的情况算了
    LL res = calc(u, v);
    for (int k = 2; k <= n; k++) {
        // t 是我们当前要新加入的编号
        int t = k - 1;
        if (exist(u, v, t)) {
            // t 本来就在 u 到 v 的路径上了，则不用更新链端点
        } else if (exist(t, u, v)) {
            // v 在 t 到 u 的路径上，说明 v 应该更新成 t
            v = t;
        } else if (exist(t, v, u)) {
            u = t;
        } else {
            break;
        }
        res += calc(u, v);
    }
    cout << res << "\n";
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);
    
    int T = 1;
    // cin >> T;
    while (T--) {
        solve();
    }
    
    return 0;
}
```

---

### 题解 5：AT_abc438_f 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2025-12-28 13:24
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ej906tao

考虑枚举 mex。假设当前枚举的是 $x$，这样要求一条路径上 $[0,x-1]$ 全部出现，而 $x$ 不出现，$[x+1,n-1]$ 则不做要求。

发现要求 $x$ 不出现这个性质是可以不需要的。我们可以通过容斥，假设让 $[0,x-1]$ 全部出现的方案数为 $f_x$，那么 $f_x-f_{x+1}$ 便是 $[0,x-1]$ 全部出现，而 $x$ 不出现的方案数。

然后考虑计算 $f_x$。从小到大枚举 $x$，就相当于问你 $[0,x-1]$ 编号的点能不能构成一条链。

我们维护链的两个端点 $l,r$，并支持加点。最初 $l=r=0$。

+ 两个端点都是 $0$：最初情况，令 $l\leftarrow x$。

+ $r=0$：

   + 若 $\operatorname{LCA}(l,x)=l$，说明 $x$ 接在 $l$ 的下面，令 $l\leftarrow x$。
   + 若 $\operatorname{LCA}(l,x)=0$，说明 $x$ 在根节点不同于 $l$ 的另一棵子树内，依旧可以构成链，令 $r\leftarrow x$。
   + 若 $\operatorname{LCA}(l,x)=x$，说明 $x$ 在 $0$ 到 $l$ 这条链上，没有影响。
   + 否则 $x$ 不在 $0$ 到 $l$ 这条链上。

+ 两个端点都不为 $0$。

  + 若 $\operatorname{LCA}(l,x)=l$，说明 $x$ 接在 $l$ 的下面，令 $l\leftarrow x$。
  + 若 $\operatorname{LCA}(r,x)=r$，说明 $x$ 接在 $r$ 的下面，令 $r\leftarrow x$。
  + 若 $\operatorname{LCA}(l,x)=x$ 或 $\operatorname{LCA}(r,x)=x$，说明 $x$ 在 $l$ 到 $r$ 这条链上，没有影响。
  + 否则 $x$ 不在 $l$ 到 $r$ 这条链上。

加入 $x$，维护 $l,r$ 后考虑计算方案数。$f_x$ 等于链两个端点的子树大小之积。注意当 $r=0$ 时，右端点的子树大小需要特判。

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 200005
using namespace std;
int n,sum,ans,l=1,r=1,top[N],dep[N],sz[N],wc[N],f[N],to[N],res[N];
vector<int>v[N];
void dfs1(int k,int fa)
{
	dep[k]=dep[fa]+1;
	sz[k]=1;
	f[k]=fa;
	for(int now:v[k])
	{
		if(now==fa) continue;
		dfs1(now,k);
		sz[k]+=sz[now];
		if(sz[now]>sz[wc[k]]) wc[k]=now;
	}
	return;
}
void dfs2(int k,int Top)
{
	top[k]=Top;
	if(wc[k]) dfs2(wc[k],Top);
	for(int now:v[k]) if(now!=f[k]&&now!=wc[k]) dfs2(now,now);
	return;
}
void dfs3(int k,int x)
{
	to[k]=x;
	for(int now:v[k]) if(now!=f[k]) dfs3(now,x);
	return;
}
int LCA(int x,int y)
{
	while(top[x]!=top[y])
	{
		if(dep[top[x]]<dep[top[y]]) swap(x,y);
		x=f[top[x]];
	}
	if(dep[x]<dep[y]) return x;
	return y;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<n;i++)
	{
		int x,y;
		cin>>x>>y;
		x++,y++;
		v[x].push_back(y);
		v[y].push_back(x);
	}
	dfs1(1,0);
	dfs2(1,0);
	for(int now:v[1]) dfs3(now,now);
	res[1]=n;
	for(int now:v[1]) res[1]+=sz[now]*sum,sum+=sz[now];
	for(int i=2;i<=n;i++)
	{
		int lca1=LCA(l,i),lca2=LCA(r,i);
		if(l==1&&r==1) l=i;
		else if(r==1)
		{
			if(lca1==1) r=i;
			else if(lca1==l) l=i;
			else if(lca1!=i) break;
		}
		else
		{
			if(lca1==l) l=i;
			else if(lca2==r) r=i;
			else if(lca1!=i&&lca2!=i) break;
		}
		if(r==1) res[i]=sz[l]*(n-sz[to[l]]);
		else res[i]=sz[l]*sz[r];
	}
	for(int i=1;i<=n;i++) res[i]-=res[i+1];
	for(int i=1;i<=n;i++) ans+=i*res[i];
	cout<<ans;
	return 0;
}
```

---

### 题解 6：solution to AT_abc438_f

- 作者：b1tset（UID 697898）
- 发布时间：2025-12-27 22:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/wn6rwd53

线性做法。

题目让你求的东西显然不好直接做，考虑换个思考主体。

记 $u, v$ 两点路径的 ${\rm mex}$ 为 ${\rm mex}_{u, v}$。考虑对于每个 $w$，求出满足 ${\rm mex}_{u, v} = w$ 的路径个数 $cnt_w$，那么其对答案的贡献就是 $cnt_w \times w$，这下就清爽了很多。

然后考虑到所有不经过 $0$ 的路径的贡献都是 $0$，那么为了方便分析，钦定树根为 $0$，使得所有有贡献的路径都经过根节点，且这些路径都能用两个点表示，记这俩点为 $tx$ 和 $ty$，那么路径能拆分成 $tx \rightarrow 0$ 和 $ty \rightarrow 0$ 两个部分。那么满足 ${\rm mex}_{u, v} = w$ 的路径需要满足路径上有节点 $0, 1, 2, \dots, w - 2, w - 1$，并且没有节点 $w$。而维护这件事情是简单的。具体地，在代码中直接维护 $tx$ 和 $ty$，并从小到大枚举 $w$。每次增加 $w$ 时要在 ${\rm mex} = w - 1$ 时的 $tx$ 和 $ty$ 基础上增加点 $w - 1$，并保证路径上不出现 $w$，这个可以用判断点是否在子树中来进行更新。于是就做完了。

实现稍微有点细节，要对 $tx = 0, ty = 0$；$tx \neq 0, ty = 0$ 和 $tx \neq 0, ty \neq 0$ 三种情况分类讨论一下。

时间复杂度 $O(n)$。

::::success[Code]
```cpp
// 一切肆无忌惮，终将加倍偿还。
// 只靠样例与自己。
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const int N = 2e5;
int n, dfn[N + 5], dfn_cnt = 0, sz[N + 5], ffa[N + 5];
vector<int> g[N + 5];
void dfs(int u, int f) {
	sz[u] = 1, dfn[u] = ++dfn_cnt;
	if (f == 0) ffa[u] = u; 
	else if (u) ffa[u] = ffa[f]; // ffa 表示点 u 除根节点深度最浅的祖先，用于保证两个点的 lca 为根节点 0
	for (auto& v : g[u]) {
		if (v == f) continue ;
		dfs(v, u); sz[u] += sz[v];
	}
}
bool in(int u, int v) { return (dfn[u] <= dfn[v] && dfn[u] + sz[u] - 1 >= dfn[v]); }
// 用 dfn 判断 v 是否在 u 的子树中
int main() {
	ios :: sync_with_stdio(0); cin.tie(0); cout.tie(0);
	cin >> n;
	for (int i = 1, u, v; i < n; i++) {
		cin >> u >> v;
		g[u].push_back(v), g[v].push_back(u);
	}
	dfs(0, 0);
	int tx = 0, ty = 0;
	ll ans = 0;
	for (int mex = 1, a, b; mex <= n; mex++) {
		if (in(tx, mex - 1)) tx = mex - 1;
		else if (in(mex - 1, tx)) ;
		else if (in(ffa[tx], mex - 1)) break ; 
		else if (in(ty, mex - 1)) ty = mex - 1;
		else if (in(mex - 1, ty)) ;
		else break ; // 更新 tx, ty。不合法的时候就退出
		if (tx == 0 && ty == 0) { // 三种情况分类讨论
			++ans; int lst = n - sz[1];
			for (auto& v : g[0]) {
				if (in(v, mex)) {
					lst -= (sz[v] - sz[1]);
					ans += 1ll * (sz[v] - sz[1]) * lst;
				} else {
					lst -= sz[v];
					ans += 1ll * sz[v] * lst;
				}
			}
		} else if (ty == 0) {
			a = sz[tx], b = n - sz[ffa[tx]];
			if (in(mex, tx)) continue ; // 路径上出现了不该出现的东西！
			if (in(tx, mex)) a -= sz[mex]; // 不能经过值为 mex 的点！
			else if (!in(ffa[tx], mex)) b -= sz[mex]; // 不能经过值为 mex 的点！
			ans += 1ll * a * b * mex;
		} else {
			a = sz[tx], b = sz[ty];
			if (in(mex, tx)) continue ; // 路径上出现了不该出现的东西！
			if (in(mex, ty)) continue ; // 路径上出现了不该出现的东西！
			if (in(tx, mex)) a -= sz[mex]; // 不能经过值为 mex 的点！
			if (in(ty, mex)) b -= sz[mex]; // 不能经过值为 mex 的点！
			ans += 1ll * a * b * mex;
		}
	}
	cout << ans << '\n';
	return 0;
}

```
::::

---

### 题解 7：题解：AT_abc438_f [ABC438F] Sum of Mex

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2025-12-28 12:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/fjfa0mog

小思维大分讨，赛后两小时才 AC，难评。

直接 dp 无法维护数集，考虑枚举 $\mathrm{mex}=k$。
:::info[$\mathrm{mex}=k$ 分析 $1$]
显然 $\forall[0,k)$ 包含，$k$ 不包含。提供两种方法：

- 直接容斥，把 $k$ 的子树刨去。好想，赛时做法。
- 考虑此时贡献为 $k$，不妨转化为对于 $\forall_{0\le i\le k}[0,i)$ 不限制 $i$ 不包含且贡献 $1$。不难想，略好写。
:::
:::info[$\mathrm{mex}=k$ 分析 $2$]
首先 $<k$ 的点必须在一条链上。

但**不一定是完整的链**，比如 $k=2$ 时可能存在合法链 $1→10→0$。

显然存在链 $[0,K)$，使得 $\forall_{i\le K}[0,i)$ 为 $[0,K)$ 子链，链 $\forall_{i\le K}[0,i)$ 不存在。考虑维护链 $[0,K)$，
:::
思路很简单，考虑实现细节。
:::info[维护链]
链唯一，直接朴素从小到大添加。还是两种方法。

- 赛后做法：考虑以 $0$ 为根，维护链两侧的 dfn，判断哪边能加进去。细节：

  1. 特判 $k=1$。
  2. 特判链端点为 $0$。
- 与上一种相似，但是反过来暴力跳 father，更容易写。~~自己没想到~~。
- 用 lca 搞出链，判断链是否重叠。感觉挺麻烦。

我用法 $1$。
:::

- $k=0$ 无答案贡献，不管。
- $k>1$ 考虑当前子链两端。
- $k=1$ 特判，经过单个节点的路径数。
- 做法 $1$ 中 $k=K$ 需特判，因为 $K$ 不在链上。

写调红温了。[容斥法](https://atcoder.jp/contests/abc438/submissions/72057677) || [贡献法](https://atcoder.jp/contests/abc438/submissions/72058262)

:::success[easiet code?]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=2e5+10,M=N<<1;
ll d[M],s[N],h[N],f[N],n,x,y,p;
ll S=1,B,E; vector<ll> a[N];
void dfs(ll u,ll fa){
	s[u]=1,f[u]=fa;
	for(auto v:a[u]) if(v!=fa)
	dfs(v,u),s[u]+=s[v];
}
int main(){
	scanf("%lld",&n);
	for(ll i=1;i<n;i++){
		scanf("%lld%lld",&x,&y);
		a[x].push_back(y);
		a[y].push_back(x);
	}
	dfs(0,-1); ll G=n;
	for(auto v:a[0]) G-=s[v],S+=s[v]*G;
	G=-1,B=E=n+1,h[0]=B,p=1;
	for(;p<n;p++){
        if(h[p]) continue;
        ll t=1; s[1]=p;
        while(!h[s[t]])
        s[t+1]=f[s[t]],t++;
        if(s[t]==d[B])
        for(ll i=t-1;i>=1;i--)
        d[--B]=s[i],h[s[i]]=B;
        else if(s[t]==d[E])
        for(ll i=t-1;i>=1;i--)
        d[++E]=s[i],h[s[i]]=E;
        else break;
	}
	dfs(d[E],-1); ll L=h[0],R=h[0];
	for(ll i=1;i<p;i++){
		L=min(L,h[i]),R=max(R,h[i]);
		S+=s[d[L]]*(s[d[E]]-s[d[R-1]]);
	}
	printf("%lld",S);
	return 0;
}

---

### 题解 8：题解：AT_abc438_f Sum of Mex

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2025-12-28 21:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/zhn37zos

非常暴力地拆个贡献并暴力地跳祖先的题，怎么赛时没调出来呢（/cf）。

对于这种 $\text{mex}$ 相关的题，显然直接求是不可能的，明智的选择是拆贡献。具体而言，我们从小到大扫 $\text{mex}$ 的值，每个值能产生贡献当且仅当路径包含 $0$ 到该值的所有节点且不包含该节点，很明显当小于该数的数不在一条链上时一定无贡献（且后面一定也无贡献，直接 `break` 掉），当该数在原节点构成的链上时亦无贡献。

考虑具体处理这些情况，可以暴力跳祖先，跳到原链上节点为止（由于每个节点最多只会被它所有儿子各跳到一遍，故时间复杂度是对的）。如果原本就在链上，无贡献；跳到链的端点，计算贡献后标记为新链端点；跳到非端点——不在一条链上，直接 `break` 掉。

接下来细说计算贡献（以下规定 $0$ 为根节点）。我们需要统计经过一条链且不经过链外一点的简单路径条数。$\text{mex}=1$ 单独先处理掉（子树大小前缀和乘该子树大小累和，但排除 $1$ 子树），对于剩下情形，根节点子树大小默认减去链所在子树大小，我们的贡献便是链一端子树大小乘上链另一端子树大小（其中跳到的一端要减去当前数子树）（再乘上该数）。

可能上面说的有点抽象，详见代码。

::::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,d[300010],s[300010],pa[21][300010],d1,d2;
bool vis[300010];
vector <int> b[300010];
long long ans;
void dfs(int id)
{s[id]=1;
 for(int i=1;i<=20;i++)
 pa[i][id]=pa[i-1][pa[i-1][id]];
 for(int i=0;i<b[id].size();i++)
 {if(d[b[id][i]]) continue;
  d[b[id][i]]=d[id]+1;pa[0][b[id][i]]=id;
  dfs(b[id][i]);
  s[id]+=s[b[id][i]];
 }
}
bool upd(int id,int y,int ss)
{if(vis[id])
 {if(id==d1)
  {ans+=(long long)(s[d1]-ss)*s[d2]*y;
   d1=y;
  }
  else if(id==d2)
  {ans+=(long long)(s[d2]-ss)*s[d1]*y;
   d2=y;
  }
  else return false;
  return true;
 }
 vis[id]=true;
 return upd(pa[0][id],y,ss);
}
signed main()
{cin>>n;
 if(n==2) {cout<<"3\n";return 0;}
 for(int i=1,u,v;i<n;i++)
 {cin>>u>>v;
  b[u].push_back(v);
  b[v].push_back(u);
 }
 //0 号点当根
 d[0]=1;dfs(0);d1=d2=0;vis[0]=true;
 //跳祖先可以暴力
 upd(1,1,s[1]);
 int cnt=0;ans=1;//0->0
 for(int i=0;i<b[0].size();i++)
 if(!vis[b[0][i]]) {ans+=(long long)(cnt+1)*s[b[0][i]];cnt+=s[b[0][i]];}
 else {ans+=(long long)(cnt+1)*(s[b[0][i]]-s[1]);cnt+=s[b[0][i]]-s[1];s[0]-=s[b[0][i]];}
 for(int i=2;i<n;i++)
 {
  if(vis[i]) {if(i==n-1) ans+=n;continue;}//无贡献
  if(!upd(i,i,s[i])) 
  {ans+=(long long)s[d1]*s[d2]*i;
   break;//节外生枝
  }
  if(i==n-1) ans+=n;
  //cout<<ans<<' ';
 }
 cout<<ans;
}

---

### 题解 9：题解：AT_abc438_f [ABC438F] Sum of Mex

- 作者：FReQuenter（UID 527598）
- 发布时间：2025-12-28 11:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1o8ji9x6

考虑对路径计数。

考虑一条路径贡献的 $\text{mex}$，必须要包含所有 $0,1,\cdots,\text{mex}-1$ 的点。

那么考虑按照编号从小到大加入所有的点。

分类讨论一下：

- 加入的点在原来的 已有路径 的端点的子树内，那么需要更新新的路径端点，并且计算 经过原来的已加入点 但是 不经过这个新加入点 的路径数量，这部分的贡献确定。

- 加入的点在原来的 已有路径 的路径上，这部分没有贡献。

- 加入的点无法和原来的点连成一条路径，这时候 剩下没有被计算的 包含 已有路径 的 路径 的贡献都是当前加入的点，直接计算即可。

自己画个图会便于理解。

对于计数：我们钦定 1 为树根，那么 已有路径 一定经过 1，直接用两个端点的 $\text{size}$ 乘起来就可以。

一点细节：

- 初始化时最好把 0,1 的贡献提前算好，不然现在没有路径。

- 使用 $\text{size}$ 计算的话，需要特判路径端点是不是 1。

看代码就懂了。

个人感觉样例强度不错（

$O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 200005
using namespace std;
int n;
vector<int> gv[N];
int sz[N],son[N],dep[N],fa[N];
void dfs1(int now,int fat){
    fa[now]=fat;
    dep[now]=dep[fat]+1;
    sz[now]=1;
    for(auto nx:gv[now]){
        if(nx==fat) continue;
        dfs1(nx,now);
        sz[now]+=sz[nx];
        if(sz[son[now]]<sz[nx]) son[now]=nx;
    }
}
int L[N],R[N],dfn[N],tot,top[N];
void dfs2(int now,int fat,int tp){
    L[now]=++tot;
    dfn[tot]=now;
    top[now]=tp;
    if(son[now]) dfs2(son[now],now,tp);
    for(auto nx:gv[now]){
        if(nx==fat or nx==son[now]) continue;
        dfs2(nx,now,nx);
    }
    R[now]=tot;
}
int lca(int x,int y){
    while(top[x]!=top[y]){
        if(dep[top[x]]>dep[top[y]]) x=fa[top[x]];
        else y=fa[top[y]];
    }
    if(dep[x]>dep[y]) return y;
    return x;
}
int ans;
bool isson(int x,int y){
    if(x==n+1) return 0;
    return lca(x,y)==y;
}
bool onroad(int a,int x,int y){
    if(a==n+1) return 0;
    return lca(a,x)==a or lca(a,y)==a;
}
int x=1,y=2,cc=2;
int S(int x){
    return x==1?(sz[x]-sz[cc]):sz[x];
}
int gtop(int x){
    while(1){
        if(top[x]==1) return son[1];
        if(fa[top[x]]==1) return top[x];
        x=fa[top[x]];
    }
}
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin>>n;
    for(int i=1;i<n;i++){
        int u,v;
        cin>>u>>v;
        u++,v++;
        gv[u].push_back(v);
        gv[v].push_back(u);
        // cout<<u<<' '<<v<<endl;
    }
    dfs1(1,0);
    dfs2(1,0,1);
    while(fa[cc]!=1) cc=fa[cc];
    // cout<<"cc "<<cc<<' '<<sz[x]-sz[cc]<<endl;
    vector<int> rb;
    for(auto nx:gv[1]) if(nx!=cc) rb.push_back(sz[nx]);
    ans+=n-sz[2];
    // cout<<ans<<endl;
    int s=0;
    for(auto nx:rb) ans+=s*nx,s+=nx;
    for(auto nx:rb) ans+=nx*(sz[cc]-sz[2]);
    // cout<<ans<<endl;
    for(int i=3;i<=n+1;i++){
        if(x!=1 and isson(i,x)){
            ans+=sz[y]*(S(x)-sz[i])*(i-1);
            x=i;
        }
        else if(isson(i,y)){
            ans+=S(x)*(sz[y]-sz[i])*(i-1);
            y=i;
        }
        else if(i!=n+1 and x==1 and gtop(i)!=cc){
            ans+=sz[y]*(S(x)-sz[i])*(i-1);
            x=i;
        }
        else if(onroad(i,x,y)){
            continue;
        }
        else{
            ans+=S(x)*sz[y]*(i-1);
            // cout<<"crs"<<endl;
            break;
        }
        // cout<<"aft "<<i<<": "<<x<<", "<<y<<' '<<ans<<endl;
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 10：题解：AT_abc438_f [ABC438F] Sum of Mex

- 作者：XiaoZi_qwq（UID 527070）
- 发布时间：2025-12-28 10:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/19icrlqn

首先，考虑拆贡献，将每一个数字对 $mex$ 的贡献分开考虑。

先考虑 $0$ 的，那么就是经过 $0$ 的路径数量，可以先以 $0$ 为根求一遍子树大小，然后枚举儿子统计贡献即可。

再考虑 $1$ 的，那么就是同时经过 $0,1$ 的路径数量，那么可以维护树上一条路径，保证该路径的 $mex$ 至少为当前枚举的数字加一。加入一个数字就是从该数字一直跳父亲，直到跳到当前路径的一端（跳不到就说明无解），然后把跳父亲过程中经过的点加入路径。此时的答案就是路径两端子树大小的乘积（如果某一端是 $0$ 需要特判）。

时间复杂度为 $O(n)$。

```cpp
#include<bits/stdc++.h>
bool st;
#define inf 0x3f3f3f3f
#define Inf (1ll<<60)
#define For(i,s,t) for(int i=s;i<=t;++i)
#define Down(i,s,t) for(int i=s;i>=t;--i)
#define ls (i<<1)
#define rs (i<<1|1)
#define lowbit(x) ((x)&(-(x)))
#define End {printf("NO\n");exit(0);}
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef pair<int,int> pii;
inline void ckmx(int &x,int y){x=(x>y)?x:y;}
inline void ckmn(int &x,int y){x=(x<y)?x:y;}
inline void ckmx(ll &x,ll y){x=(x>y)?x:y;}
inline void ckmn(ll &x,ll y){x=(x<y)?x:y;}
inline int min(int x,int y){return x<y?x:y;}
inline int max(int x,int y){return x>y?x:y;}
inline ll min(ll x,ll y){return x<y?x:y;}
inline ll max(ll x,ll y){return x>y?x:y;}
#define gc() getchar()
#define read() ({\
    int x = 0, f = 1;\
    char c = gc();\
    while(c < '0' || c > '9') f = (c == '-') ? -1 : 1, c = gc();\
    while(c >= '0' && c <= '9') x = x * 10 + (c & 15), c = gc();\
    f * x;\
})
void write(int x){
    if(x>=10) write(x/10);
    putchar(x%10+'0');
}
const int N=2e5+100,M=31;
int n;
struct Edge{int from,to;}e[N<<1];
int h[N],num;
void add(int f,int t){e[++num]=Edge{h[f],t},h[f]=num;}
int sz[N],dfn[N],dfu,rk[N],f[N];
void dfs(int u,int fa){
    sz[u]=1;
    dfn[u]=++dfu,rk[dfu]=u;
    f[u]=fa;
    for(int i=h[u];i;i=e[i].from){
        int v=e[i].to;
        if(v==fa) continue;
        dfs(v,u);
        sz[u]+=sz[v];
    }
}
ll ans;
bool vis[N];
int main()
{
    n=read();
    int u,v;
    For(i,2,n) u=read(),v=read(),add(u,v),add(v,u);
    dfs(0,0);
    ans=1;
    int nw=1;
    for(int i=h[0];i;i=e[i].from){
        int v=e[i].to;
        ans+=1ll*nw*sz[v];
        nw+=sz[v];
    }
    int l=0,r=0,tp=1,k=0;
    for(int i=h[0];i;i=e[i].from){
        int v=e[i].to;
        if(dfn[v]<=dfn[1] && dfn[1]<=dfn[v]+sz[v]-1)
            k=v;
    }
    For(i,1,n-1){
        if(!vis[i]){
            if(dfn[l]<=dfn[i] && dfn[i]<=dfn[l]+sz[l]-1){
                u=i;
                while(u!=l) vis[u]=1,u=f[u];
                l=i;
            }
            else if(dfn[r]<=dfn[i] && dfn[i]<=dfn[r]+sz[r]-1){
                if(r==0 && dfn[k]<=dfn[i] && dfn[i]<=dfn[k]+sz[k]-1)
                    break;
                u=i;
                while(u!=r) vis[u]=1,u=f[u];
                r=i;
            }
            else
                break;
        }
        while(vis[tp]) ++tp;
        if(r==0)
            ans+=1ll*sz[l]*(n-sz[k]);
        else
            ans+=1ll*sz[l]*sz[r];
    }
    printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 11：题解：AT_abc438_f [ABC438F] Sum of Mex

- 作者：lw393（UID 1033990）
- 发布时间：2025-12-28 08:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i43sx0bl

直接拆！

我们定义 $f_i$ 表示 mex 大于等于 $i$ 的路径个数。

我们就会有答案为 $\sum_{i=1}^n f_i$。

然后我们考虑怎么求这个 $f_i$：

首先就是以 $0$ 为根，方便处理。这样我们不难求出每个子树的大小与所有节点的 dfs 序。先求 $f_1$，他就是路径中必须包含 $0$ 的路径数，只需要遍历一遍 $0$ 的儿子求出：

```cpp
int ans = n, cnt = 0;
for(auto v : G[0]) {
	ans += cnt * siz[v]; cnt += siz[v];
}
```

然后就是考虑 $f_2$，他需要特殊处理，因为是有关 $1$ 号节点的。我们不妨定义 $p$ 为 $1\sim 0$ 的路径的最靠近 $0$ 的节点，我们就知道从 $1$ 出发，能跨过 $0$ 以后到达的节点就是 $n - siz_p$。而另一半就是 $1$ 子树内的所有点，即 $siz_1$，所以 $f_2 = siz_1(n - siz_p)$。

然后考虑 $f_i(i\ge 2)$。

我们发现只有存在一条链中存在 $0\sim i-1$ 的所有编号才会有 $f_i \not= 0$。我们不妨令链的端点为 $l,r$。我们会有对于 $0\sim i-2$ 的链去扩展成 $0 \sim i-1$ 的链。我们会发现对于 $i-1$ 是 $l$ 或者 $r$ 的祖先，$l,r$ 可以不变（读者不妨画图理解）。

然后我们去思考，发现如果 $i-1$ 为 $l,r$ 其中之一的儿子才能扩展。这里需要有一个 corner case。就是对于 $l,r$ 中的一个为 $0$ 时，这个 $i-1$ 所在的子树一定不能是以 $p$ 为根的子树。

然后剩下的就是维护 $siz_l$ 与 $siz_r$，这个有预处理。得到此时的 $f_i = siz_l\times siz_r$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 2e5 + 5;

vector<int> G[N];
int rev[N], dfn[N], num, siz[N];

void dfs(int u, int fa) {
	dfn[u] = ++num; rev[num] = u; siz[u] = 1;
	for(auto v : G[u]) {
		if(v == fa) continue;
		dfs(v, u); siz[u] += siz[v];
	}
}

void solve() {
	int n; cin >> n;
	for(int i = 1; i < n; i++) {
		int u, v; cin >> u >> v;
		G[u].push_back(v); G[v].push_back(u);
	} 
	dfs(0, -1);
	int ans = n, cnt = 0;
	for(auto v : G[0]) {
		ans += cnt * siz[v]; cnt += siz[v];
	}
	int l = 0, r = 1, p;
	int sizl = 0, sizr = siz[1];
	for(auto v : G[0]) {
		if(dfn[v] <= dfn[1] && dfn[v] + siz[v] > dfn[1]) p = v;
	}
	sizl = n - siz[p];
	auto check = [&](int u, int v) -> bool {
		return dfn[u] <= dfn[v] && dfn[u] + siz[u] > dfn[v];
	}; 
	ans += sizl * sizr;
	for(int i = 2; i < n; i++) {
		if(check(i, r) || check(i, l)) { ans += sizl * sizr; continue; }
		else if(check(r, i)) {
			r = i; sizr = siz[i];
		} else if(check(l, i)) {
			int temp = 0;
			for(auto v : G[l]) {
				if(check(v, i)) temp = v;
			}
			if(l == 0 && temp == p) break;
			l = i; sizl = siz[i];
		} else break;
		ans += sizl * sizr;
	}
	cout << ans << '\n';
}

signed main() {
	ios::sync_with_stdio(false);
	ios_base::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	// For Problem with file IO
	// #ifndef CPH
	//   freopen(".in", "r", stdin);
	//   freopen(".out", "w", stdout);
	// #endif
	int t = 1;
	// cin >> t;
	while(t--) {
		solve();
	}
	return 0;
}
```

---

### 题解 12：創 -汝ら新世界へ歩む者なり-

- 作者：xzy_sf（UID 780320）
- 发布时间：2025-12-28 17:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qbwalipb

> 给定一个 $N$ 个节点的树 $T$，顶点的编号从 $0$ 到 $N-1$，设 $f(u,v)$ 表示 $u\to v$ 简单路径上编号的 $\text{mex}$，求：
> $$
> \sum_{0\le i\le j<N}f(i,j)
> $$
> $2\le N\le 2\times 10^5$

**Analysis**

拆贡献。

那么对于这种题，肯定是要转变枚举对象的。在这里就枚举 $\text{mex}$ 的值。然后若设 $g(i)$ 表示 $\text{mex}$ 值为 $i$ 的路径有多少条，这个式子就变成了 $\sum_{i=1}^{N}g(i)\times i$。

注意在这个式子中，当 $\text{mex}$ 值为 $0$ 时，是产生不了贡献的，即路径中必须含 $0$ 号点才有可能产生贡献。因此我们把 $0$ 号点提到根上来，那么每条有贡献的路径一定都是经过根节点的路径的。

你会发现，若要求 $g(i)$，相当于就是在问，一定包含 $0\sim i-1$，不包含的 $i$ 的路径条数有多少。这个不包含 $i$ 的限制，放在这就很难受。

这里有个 trick，不妨设 $h(i)$ 表示 $\text{mex}$ 值**大于等于** $i$ 的路径的条数，此时答案就变成了 $\sum_{i=1}^{N} h(i)$。你会发现这个定义就等价于，必须包含 $ 0\sim i-1$ 的路径条数有多少，这就很好了啊。

于是我们考虑动态的维护过根节点的一条路径，使其刚好包含 $0\sim i-1$ 的结点，此时若这个路径两头分别为 $x,y$，则答案就为两头的子树大小相乘。

**Implementation**

对于具体实现，相当于我们每次要往路径中加一个 $v$ 点，分讨一下。

若 $v$ 在这个路径中，那就很好，不用加了。

否则我们从 $v$ 开始往上跳，如果跳到了其中一个端点，那么就把经过的位置都加进去，然后把一个端点该成 $v$。否则，就说明路径不存在，可以直接 break 了。

注意到每个点至多访问一次，复杂度是 $O(n)$ 的。

[Submission](https://atcoder.jp/contests/abc438/submissions/72062499)

---

### 题解 13：题解：AT_abc438_f Sum of Mex

- 作者：Imerance1018（UID 1016560）
- 发布时间：2025-12-28 16:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6qyo0h6e

令节点下标从 $1$ 开始。

定义 $S_i$ 为树上包含所有编号小于等于 $i$ 的节点的最小连通块，则一条路径对和的贡献大于等于 $i$ 当且仅当这条路径包含 $S_i$。

把每条路径对答案的贡献下放到它包含的所有 $S_i$ 中。考察每个 $i$，答案即为包含 $S_i$ 的路径个数。

首先如果 $S_i$ 不是一条链显然不存在路径。不妨设 $S_i$ 两端分别为 $tp$ 和 $ed$，满足 $dep_{tp} \le dep _{ed}$。显然有两种情况：（$i=1$ 时需要特殊处理）

1. $tp$ 为 $ed$ 的祖先。定义 $son$ 表示 $tp$ 为 $ed$ 祖先的某个儿子，答案即为 $(n-sz_{son})\times sz_{ed}$。
2. $tp$ 不为 $ed$ 祖先。答案为 $sz_{tp} \times sz_{ed}$。

最后只需考虑向 $S_i$ 中加入 $i+1$ 时 $tp$ 和 $ed$ 的变化。分三种情况讨论：

1. $i+1$ 在 $tp$ 和 $ed$ 之间路径上。显然此时无影响。
2. $tp$ 在 $i+1$ 和 $ed$ 之间路径上。把 $i$ 赋值给 $tp$ 即可。$ed$ 在 $i+1$ 和 $tp$ 间的情况同理。
3. 其余情况 $S_{i+1}$ 一定不是链，停止枚举。

众所周知，$x$ 在 $y$ 和 $z$ 之间路径上当且仅当 $dis(x,y)+dis(x,z)=dis(y,z)$。使用倍增求 LCA，复杂度 $O(n \log n)$。

[code](https://atcoder.jp/contests/abc438/submissions/72036309)

---

