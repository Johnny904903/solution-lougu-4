# AT_abc485_f [ABC485F] Big Bridge

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc485_f

## 题目描述

有 $N$ 件物品，编号为 $1,2,\dots,N$，每件物品仅有一件。第 $i$ 件物品的价格为 $c_i$，价值为 $v_i$。

Takahashi 每过一次桥，当前价格至少为 $1$ 的物品的价格都会降低 $1$。

对于每个 $j=0,1,\dots,M$，求出下列值。

- 在 Takahashi 过桥 $j$ 次后，选择零件或多件物品，使所选物品的总价格不超过 $M$。求所选物品的总价值的最大值。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $M$  
> $c_1$ $v_1$  
> $c_2$ $v_2$  
> $\vdots$  
> $c_N$ $v_N$

## 输出格式

共输出 $M+1$ 行，第 $k$ 行输出 $j=k-1$ 时的答案。

## 样例

### 样例输入 #1

```text
3 4
1 3
2 5
4 8
```

### 样例输出 #1

```text
8
16
16
16
16
```

### 样例输入 #2

```text
5 6
4 6
4 7
6 11
2 4
1 2
```

### 样例输出 #2

```text
11
17
24
30
30
30
30
```

### 样例输入 #3

```text
2 1
1 4
1 7
```

### 样例输出 #3

```text
7
11
```

## 提示

## 样例 1 解释

当 $j=0$ 时，所有物品的价格均保持初始值。选择物品 $1$ 和 $2$，总价值为 $8$，这是能得到的最大值。

当 $j=1$ 时，所有物品的价格均降低 $1$。选择物品 $1$、$2$ 和 $3$，总价值为 $16$，这是能得到的最大值。

## 数据范围

- $1 \leq N \leq 10^2$。
- $1 \leq c_i \leq M \leq 10^4$。
- $1 \leq v_i \leq 10^9$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：AT_abc485_f 题解

- 作者：zhangzimu6209（UID 1061081）
- 发布时间：2026-11-22 12:41
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/9pzvqyqh

很容易想出一个 $O(nm^2)$ 的暴力，直接对于每一个次数做一次背包即可。       
考虑优化，在走过了 $j$ 次桥之后，每一个物品的价格即为 $\max(c_i-j,0)$。如果一个物品价格为 $0$，那么我们必然选择。记 $S_j$ 表示时刻 $j$ 时价格 $0$ 的物品价值和。         
正着做减物品没有前途，那么我们就倒着做加物品。记 $f_{k,i}$ 表示目前选了 $k$ 个价格非零物品总价格为 $i$ 的最大价值。
::::info[为什么要记选择非零物品数量]
因为每次少走一遍桥，非零物品的价格都会加 $1$，总计加 $k$。
::::
初始时刻（走了 $m$ 次桥），全部物品价格为 $0$，所以：
$$
f_{0,i}=0,f_{k,i}=-\infty(k > 0)
$$
那么应该如何求走过了 $j$ 次桥之后的答案呢？设当前时刻为 $cur$，下一个出现物品价格变为非 $0$ 的时刻为 $c$，那么对于 $j \in (c,cur]$，没有新的非 $0$ 物品出现，因此：
$$
ans_j = S_j + \max_{\substack{0\le k\le n\\ m-(cur-j) \times k\ge 0}} f_{k,m-(cur-j) \times k}
$$
时刻从 $cur$ 跳到了时刻 $c$，每个物品的价格加 $cur-c$，平移即可。又加入了一些价格为 $1$ 的物品。转移简单便不在此处列出了。注意此处要先平移再加物品。   

复杂度证明：
- 总共平移至多 $n$ 次，每次平移 $O(nm)$，共 $O(n^2m)$。
- 总共添加 $n$ 次，每次添加 $O(nm)$，共 $O(n^2m)$。
- 总共查询 $m$ 次，每次查询 $O(n)$，共 $O(nm)$。

总复杂度：$O(n^2m)$。

::::success[AC 代码]
```cpp line-numbers
#include <bits/stdc++.h>
#define int long long
#define pii pair<int,int>
#define fi first
#define se second
#define ull unsigned long long
#define pb push_back
using namespace std;
const int N = 110,M = 1e4+10,inf = 1e12;
int n,m,f[N][M],sum[M],ans[M];
vector<int> p[M];
signed main() {
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin >> n >> m;
    for(int i = 1;i <= n;i ++){
        int c,v;
        cin >> c >> v;
        sum[c]+=v;
        p[c].pb(v);
    }
    for(int i = 1;i <= m;i ++){
        sum[i]+=sum[i-1];
    }
    int cur=m,maxk=0;
    memset(f,-0x3f,sizeof f);
    for(int i = 0;i <= m;i ++)  f[0][i]=0;
	for(int c = m;~c;c --){
        if(c!=0 && !p[c].size())    continue;
        for(int j = cur;j >= c;j --){
            int d=cur-j,maxn=0;
            for(int k = 1;k <= maxk;k ++){
                if(m<d*k)   break;
                maxn=max(maxn,f[k][m-d*k]);
            }
            ans[j]=sum[j]+maxn;
        }
        if(c==0)    break;
        int d=cur-(c-1);
        for(int k = 1;k <= maxk;k ++){
            if(d*k>m){
                for(int i = 0;i <= m;i ++)  f[k][i]=-inf;
                continue;
            }
            for(int i = m;i >= d*k;i --)    f[k][i]=f[k][i-d*k];
            for(int i = d*k-1;~i;i --)  f[k][i]=-inf;
        }
        for(auto v : p[c]){
            maxk++;
            for(int k = maxk;k;k --){
                for(int i = m;i;i --){
                    f[k][i]=max(f[k][i],f[k-1][i-1]+v);
                }
            }
        }
        cur=c-1;
    }
    for(int j = 0;j <= m;j ++)  cout << ans[j] << '\n';
    return 0;
}
```
::::

---

### 题解 2：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：2huk（UID 748509）
- 发布时间：2026-11-22 20:52
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/lpfu3tgw

首先原价 $\le j$ 的物品，它们都会降成 $0$，直接全选上就行。对于原价 $>j$ 的物品，我们需要做一个背包。

先将所有物品按照原价降序排序，然后 $j=m \dots 0$ 计算答案。那么免费的物品是一段后缀，预处理后缀和即可。不免费的物品是一个前缀，而且肯定越来越多，用一个指针维护目前扫到哪里，每次 $j$ 变小时加入一批新的物品。

考虑怎么处理原件变动这件事情。对于原价 $>j$ 的物品，在背包中再计一维表示选了几个。那么当 $j \to j-1$ 时，原先 $p$ 元能买到 $i$ 个物品，现在必须花 $p+i$ 元。也就是 $f_{i,p} \gets f_{i,p-i}$，这也可以形象地理解成 $f_i$ 数组右移 $i$ 位。同时，原价 $=j$ 的物品会从“免费”变成“不免费”，因此需要将它们加入背包。

将一个物品加入背包的复杂度是 $\mathcal O(n m)$，因此 $n$ 个物品就是 $\mathcal O(n^2m)$，可以接受。但是数组右移一次的复杂度是 $\mathcal O(nm)$，$m$ 轮的复杂度是 $\mathcal O(nm^2)$，不能接受。

我们考虑不实时地维护 $f$，而是记录它目前右移了几轮，设为 $k$。对于一个“需要加入至少一个物品的 $j$”，我们在加入前还原所有的 $f$，然后再做背包。这样的 $j$ 数量不多，是 $\mathcal O(n)$ 级别，因此右移的复杂度降到了 $\mathcal O(n^2m)$。


:::success[Code]
```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 110, M = 10010;

int n, m, f[N][M], res[M], suf[N];

struct Node {
	int w, v;
	bool operator <(const Node &h) const {
		return w > h.w;
	}
}a[N];

signed main() {
	cin >> n >> m;
	for (int i = 1; i <= n; ++ i ) cin >> a[i].w >> a[i].v;
	sort(a + 1, a + n + 1);
	for (int i = n; i; -- i ) suf[i] = suf[i + 1] + a[i].v;
	
	for (int i = m, k = 0, j = 1; ~i; -- i ) {
		if (j <= n && a[j].w > i) {
			for (int p = 1; p <= j; ++ p )
				for (int q = m; q; -- q )
					f[p][q] = q - k * p >= 0 ? f[p][q - k * p] : 0;
			k = 0;
		}
		while (j <= n && a[j].w > i) {
			for (int p = j; p; -- p )
				for (int q = m; q >= a[j].w - i; -- q )
					f[p][q] = max(f[p][q], f[p - 1][q - (a[j].w - i)] + a[j].v);
			j ++ ;
		}
		
		for (int p = 0; p <= j; ++ p )
			if (m - k * p >= 0) res[i] = max(res[i], f[p][m - k * p]);
		res[i] += suf[j];
		k ++ ;
	}
	for (int i = 0; i <= m; ++ i ) cout << res[i] << '\n';
	
	return 0;
}
```

---

### 题解 3：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：BLuemoon_（UID 701302）
- 发布时间：2026-11-22 08:50
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/dbfx0lbq

[link](https://www.luogu.com.cn/problem/AT_abc485_f)

## 算法

01 背包，暴力

## 思路

直接每次暴力减之后 01 背包复杂度是 $O(nm^2)$ 的。但是发现 $10^{10}$ 并没有非常爆炸。然后仔细思考发现 01 背包的复杂度其实是 $O(\sum m-c_i)$ 的。那么我们可以每次把所有 $c_i$ 减去 $1$ 再排序，把价格为 $0$ 的直接选，其它的暴力做背包。

那么在 $c_i$ 基本较大时，背包会比较快；$c_i$ 基本较小时，很快就能减完。然后就 1900ms 草过去了。

## 代码

```cpp
// BLuemoon_
#include <bits/stdc++.h>

using namespace std;
using LL = long long;
using DB = double;

const int kMaxN = 2e5 + 5;
const LL kP = 1e9 + 7;

struct P {
  LL c, v;
  bool operator<(const P &o) const { return c != o.c ? c < o.c : v > o.v; }
} a[kMaxN];

LL T = 1, n, dp[kMaxN], m, ans, cnt;
string s;

void pr(bool pr) { cout << (pr ? "Yes": "No") << '\n'; }

int main() {
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> m;
  for (int i = 1; i <= n; i++) {
    cin >> a[i].c >> a[i].v;
  }
  for (T = 0; T <= m; T++, cnt = ans = 0) {
    sort(a + 1, a + n + 1), fill(dp, dp + m + 2, 0);
    for (int i = 1; i <= n; i++) {
      if (a[i].c == 0) {
        cnt += a[i].v;
        continue;
      }
      for (int j = m; j >= a[i].c; j--) {
        dp[j] = max(dp[j], dp[j - a[i].c] + a[i].v);
      }
    }
    cout << dp[m] + cnt << '\n';
    for (int i = 1; i <= n; i++) {
      a[i].c > 0 && (a[i].c--);
    }
  }
  return 0;
}
```

---

### 题解 4：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：Cute_zsz（UID 1065628）
- 发布时间：2026-11-23 22:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ap7xp4h8

给定 $n$ 个物品，每个物品价格 $c_i$，价值 $v_i$，共有 $m$ 元。每秒所有价格 $\ge 1$ 的物品会降价 $1$ 元。对于第 $j=0,1,2,\cdots,m$ 秒，求能够购买的物品的价值最大值。

特别地，$c_i\le m$。在 $O(n^2m)$ 的时间内解决。

---

在 $0$ 秒时，这是一个平凡的 01 背包问题，因此 $O(nm)$ 的背包是要跑的，所以只需要考虑如何 $O(n)$ 转移出 $m$ 个时刻的答案。

对于第 $j$ 秒，所有原始价格 $\le j$ 的物品全部免费。考虑对 $c_i$ 降序排序，然后时光倒流。设上一刻在 $J$ 时刻，$sum$ 为上一时刻全部免费的物品价值和，目前处理了 $cnt$ 个付费物品。

由于降价等价于对我们所有购买的物品来说增加背包上限 $m$，所以 DP 的重点在于我们购买的物品数量。设 $f[i][w]$ 表示**恰好选取 $i$ 件物品**，总价格恰好为 $w$ 的最大价值。

考虑将所有原价格为 $c$ 的物品**从免费变为收费为** $1$ 的时刻 $c-1$。对于这些新出现的物品，它们价格为 $1$，因此有状态转移方程

$$
f[i+1][w+1]=\max(f[i+1][w+1],f[i][w]+v_p)
$$

```cpp
void add(ll l, ll r, ll &cnt) {
    for (ll p = l; p <= r; p ++) {
        for (ll i = cnt; i >= 0; i --)
            for (ll w = 0; w < m; w ++) {
                if (dp[i][w] <= -INF / 2) continue;
                dp[i + 1][w + 1] = max(dp[i + 1][w + 1], dp[i][w] + a[p].second);
            }
        cnt ++;
        sum -= a[p].second;     // 物品p由免费变为收费
    }
}
```

将时间从 $J$ 倒流到 $c-1$。设 $t=J-c+1$，则对于已经购买的 $i$ 个商品，它们的价格**增加** $t$，这等价于总价格增加 $w+ti$。因此有状态转移方程

$$
f[i][w+ti]=f[i][w]
$$

```cpp
void update(ll cnt, ll d) {
    memset(tmp, 0xc0, sizeof(tmp));
    for (ll i = 0; i <= cnt; i ++)
        for (ll w = 0; w <= m; w ++) {
            ll nw = w + d * i;
            if (nw > m) continue;
            tmp[i][nw] = dp[i][w];  // 原来w元买的现在需要w+id元
        }
    memcpy(dp, tmp, sizeof(dp));
}
```

使用临时数组覆盖。

然后考虑答案。在 $c-1$ 时刻，原本选取 $i$ 件物品的总价格为 $w$ 的方案变成了 $w+ti$，因此一个新方案合法，当且仅当 $w+ti\le m$，即 $w\le m-ti$。设

$$
g[i][w]=\max_{0\le x\le w}{f[i][x]}
$$

则答案为

$$
\max_{0\le i\le cnt}{g[i][m-ti]}
$$

每次处理的时间区间内，收费物品集合不会发生变化，因此答案有效到产生下一个付费物品时间之前。

设有 $k$ 种不同的价格，背包的转移都是 $O(nm)$ 的，总复杂度为 $O(knm)=O(n^2m)$。

::::warning[理解了再看喵 ~]

```cpp
#include <bits/stdc++.h> 
#define endl '\n'
using namespace std;

typedef long long ll;
typedef pair <ll, ll> PII;
const ll N = 1e4 + 10;
const ll INF = (1LL << 60);

ll n, m, dp[105][N], g[105][N], res[N], tmp[105][N], sum;
PII a[N];

void init() {
    for (ll j = a[1].first; j <= m; j ++) res[j] = sum;     // 对j>=c[1]，所有物品免费
    memset(dp, 0xc0, sizeof(dp));
    dp[0][0] = 0;
}

void update(ll cnt, ll d) {
    memset(tmp, 0xc0, sizeof(tmp));
    for (ll i = 0; i <= cnt; i ++)
        for (ll w = 0; w <= m; w ++) {
            ll nw = w + d * i;
            if (nw > m) continue;
            tmp[i][nw] = dp[i][w];  // 原来w元买的现在需要w+id元
        }
    memcpy(dp, tmp, sizeof(dp));
}

void add(ll l, ll r, ll &cnt) {
    for (ll p = l; p <= r; p ++) {
        for (ll i = cnt; i >= 0; i --)
            for (ll w = 0; w < m; w ++) {
                if (dp[i][w] <= -INF / 2) continue;
                dp[i + 1][w + 1] = max(dp[i + 1][w + 1], dp[i][w] + a[p].second);
            }
        cnt ++;
        sum -= a[p].second;     // 物品p由免费变为收费
    }
}

void get_g(ll cnt) {
    for (ll i = 0; i <= cnt; i ++) {
        g[i][0] = dp[i][0];
        for (ll w = 1; w <= m; w ++) g[i][w] = max(g[i][w - 1], dp[i][w]);
    }
}

void solve(ll r, ll cnt) {
    ll low = a[r + 1].first;    // 答案有效到产生下一个新增价格为1的付费物品时间之前
    for (ll j = a[r].first - 1, t = 0; j >= low; j --, t ++) {
        ll x = -INF;
        for (ll k = 0; k <= cnt; k ++) {
            if (m - t * k < 0) continue;
            x = max(x, g[k][m - t * k]);
        }
        res[j] = sum + x;
    }
}

int main()
{
    ios::sync_with_stdio(0), cout.tie(0), cin.tie(0);

    cin >> n >> m;
    for (ll i = 1; i <= n; i ++) {
        cin >> a[i].first >> a[i].second;
        sum += a[i].second;
    }
    sort(a + 1, a + n + 1, greater <PII> ());
    init();

    ll J = m, cnt = 0;   // 上一次修改dp的时间，已经买了多少种物品
    for (ll l = 1; l <= n; ) {
        ll r = l;
        while (r < n && a[r + 1].first == a[l].first) r ++; // 区间[l,r]的是新增的付费物品，价格是1
        ll d = J - (a[l].first - 1);    // 将c[l]变成1的时间

        update(cnt, d);     // 之前物品价格增加d
        add(l, r, cnt);  // 新增了若干价格为1的物品
        get_g(cnt);
        solve(r, cnt);

        J = a[l].first - 1;
        l = r + 1;
    }

    for (ll j = 0; j <= m; j ++) cout << res[j] << endl;
    return 0;
}
```

::::

---

### 题解 5：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：yuxuant（UID 1594117）
- 发布时间：2026-11-22 09:05
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/iyyew121

## Big Bridge ~~乱搞~~题解

[传送门](https://www.luogu.com.cn/problem/AT_abc485_f)/[传送门](https://atcoder.jp/contests/abc485/tasks/abc485_f)\
听说暴力可以通过，还有倒着 dp 可以通过。\
但是有一种看着像乱搞的做法，实际上复杂度在随机数据下很优。

### 思路

暴力思路：对于每个 $j$，背包算出过 $j$ 次桥的最大收益，价格降为 $0$ 的直接选。时间复杂度 $O(m^2\cdot n)$ ~~可以过~~。

容易想到，价格（price）越小，能获得的价值越大，所以输出的数单调不减。

如果过桥 $i$ 次和过桥 $j$ 次的结果相等，则过桥次数在 $i$ 和 $j$ 之间的数一定和它们也相等。

考虑分治，首先背包算出 $j=0,m$ 的结果。每一次计算 $mid$ 的结果，进入 $l$ 到 $mid$ 和 $r$ 到 $mid$ 两个更小区间。\
每次进入，判断 $l$ 和 $r$ 的结果是否相等（一定计算过），如果相等就不用继续了。\
如果 $r-l\le1$，也就是 $l=r$ 或 $l=r-1$，则因为 $l$ 和 $r$ 都计算过，直接返回就可以。

输出时如果已经计算过最直接输出，否则它一定在两个相等的得数之间，直接输出上一次的数。

时间复杂度在随机数据下很优，因为会有大块的相等结果。

### AC 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m,c[105],v[105],ans[10005],f[10005];
void calc(int x) //背包计算
{
    fill(f,f+m+1,0);
    for(int i=1;i<=n;i++)
        for(int j=m;j>=max(0ll,c[i]-x);j--) //过桥j次后，价格变成max(0,c[i]-x)
            f[j]=max(f[j],f[j-max(c[i]-x,0ll)]+v[i]);
    ans[x]=f[m];
}
void ms(int l,int r)
{
    if(r-l<=1) return; //l=r或l=r-1，l和r都计算过，直接返回
    if(ans[l]==ans[r]) return; //l和r结果相等，不需要再算，直接返回即可
    int mid=(l+r)>>1;calc(mid); //计算mid的结果
    ms(l,mid); //计算左边
    ms(mid,r); //计算右边
}
signed main()
{
    cin>>n>>m;
    for(int i=1;i<=n;i++) scanf("%lld%lld",&c[i],&v[i]);
    fill(ans,ans+m+1,-1); //-1记录没有计算过
    calc(0),calc(m); //先计算好0和m
    ms(0,m); //开始分治
    int pre=ans[0];
    for(int i=0;i<=m;i++)
    {
        if(ans[i]==-1) printf("%lld\n",pre); //没有计算过，说明在两个相同的数中间，直接输出上一次的数
        else printf("%lld\n",ans[i]); //输出算的结果
    }
    return 0;
}
```

---

### 题解 6：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：sdtkwxt（UID 1033726）
- 发布时间：2026-11-22 14:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4xj2bpg8

倒序做。

把背包多开一维，$f_{i,j}$ 表示**已经加入的物品**中，用 $i$ 个物品、不超过 $j$ 的代价的最大价值。初始一个物品都没加。

考虑原来就已经收费的物品，每次 $j\leftarrow j-1$，所有 $f_{i,j}$ 在第二维上往右平移 $i$ 位（以前用了多少个物品，现在就要多收多少钱），超过 $m$ 的部分溢出，左侧多出来的补 $-\infty$。即完成更新。

然后这一轮要加入所有原代价恰为 $j+1$ 的所有物品，因为只有它们才从免费变成收费。把它们视为代价为 $1$，价值为输入价值的物品，直接在 $f$ 上跑 01 背包即可完成更新。

此时收费物品的贡献为 $\max_{i=0}^n f_{i,m}$。

剩下的仍然免费的物品全部无脑拿走，贡献为当前免费物品的价值和。

正序输出。

然后会发现这样做复杂度是 $O(nm^2)$ 的，瓶颈在于每次 $j$ 自减一都要花 $O(nm)$ 的时间平移。

注意到只有需要加入并更新的时候，才需要真实的 $f$。而统计收费物品的贡献时，可以用“统计位置的左移”代替“平移过程的右移”。于是乎就可以“欠”平移了。

具体而言，如果欠了 $k$ 次平移，收费物品的贡献为 $max_{i\ge 0,\; m-i\times k\ge 0} f_{i,m-i\times k}$。

对于有更新的轮次，在更新之前，欠了 $k$ 次平移，所有 $f_{i,j}$ 在第二维上往右平移 $i\times k$ 位，这样在加入物品之前，$f$ 是真实的，平移次数也从原来的 $O(m)$ 次减到了 $O(n)$ 次（由每个物品最多触发一次补平移可得）。

动态维护 $k$ 即可。$j$ 减则 $k$ 加，更新则清零。

时间复杂度：$O(n^2m)$。

代码：

```cpp
#include<bits/stdc++.h>
#define NOIP2026 using
#define RP namespace
#define PLUSPLUS std
NOIP2026 RP PLUSPLUS;
#define debug(x) cout<<"clock="<<clock()<<' '<<#x<<'='<<(x)<<'\n'
//#define getchar getchar_unlocked
using ll=long long;
inline int rd(){int x=0,f=1;char ch=getchar();for(;!isdigit(ch);ch=getchar())if(ch=='-')f=-1;for(;isdigit(ch);ch=getchar())x=(x<<3)+(x<<1)+(ch^48);return x*f;}
inline ll rdll(){ll x=0;int f=1;char ch=getchar();for(;!isdigit(ch);ch=getchar())if(ch=='-')f=-1;for(;isdigit(ch);ch=getchar())x=(x<<3)+(x<<1)+(ch^48);return x*f;}
ll ans[10005];
struct node{int c,v;}a[105];
ll f[105][10005];
signed main(){
	int n=rd(),m=rd(),p=1,k=1;
	for(int i=1;i<=n;++i)
    	fill(f[i],f[i]+m+1,LLONG_MIN>>1);
	for(int i=0;i<=m;++i)f[0][i]=0;
	ll sum=0,mx=0;
	for(int i=1;i<=n;++i)a[i].c=rd(),a[i].v=rd(),sum+=a[i].v;
	sort(a+1,a+n+1,[](const node &p1,const node &p2){return p1.c>p2.c;});
	ans[m]=sum;
	for(int j=m-1;j>=0;--j){
		if(a[p].c==j+1){
			for(int i=1;i<=n;++i){
				for(int x=m;x>=1;--x){
					if(x>i*k)f[i][x]=f[i][x-i*k];
					else f[i][x]=LLONG_MIN>>1;
				}
			}k=0;
		}while(a[p].c==j+1){
			for(int i=n;i>=1;--i)
				for(int x=m;x>=1;--x)
					f[i][x]=max(f[i][x],f[i-1][x-1]+a[p].v);
			sum-=a[p].v;
			++p;
		}mx=0;
		for(int i=1;i<=n;++i)if(m>k*i)mx=max(mx,f[i][m-k*i]);
		ans[j]=mx+sum;
		++k;
	}for(int i=0;i<=m;++i)cout<<ans[i]<<'\n';
}
```

---

### 题解 7：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：Karmallis（UID 1760930）
- 发布时间：2026-11-22 10:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/p0w9tnyb

棍木题。

价值为 $0$ 的物品单独拿出来直接选。

剩下的部分直接背包做似乎不太行，考虑分层背包，令 $f_{i,j}$ 为拿了 $\le i$ 个物品，一共 $\le j$ 块钱的最优方案，会发现我们每过一次桥会让每个 $f_i$ 整体下沉 $i$ 格，不需要每次重新算，拿 `deque` 维护这个东西可以做到每次移动 $O(n^2)$ 的时间复杂度。

删除物品比较麻烦，考虑时间倒流一下变成仅加入即可。时间复杂度 $O(n^2m)$，空间复杂度 $O(nm)$（滚动数组）。

::::info[AC Code]
```cpp
#include<bits/stdc++.h>
using namespace std;using ll=long long;using ull=unsigned long long;using uint=unsigned int;mt19937_64 rnd(time(0));

//algorithm: layered backpack
//define f_{i,j} as i items chosen, j total value
//it is simple to make a lazy decrease to all of them
//the pack should first process bigger items and get their states
//since we need the prefix states such that some items are in the pack
//but the space will go BOOM
//so instead of falling into the water, we're "rising out of it"

constexpr int N=1e2+9,M=1e4+9;
int n,m;
ll c[N],v[N],ptot,ans[M];
basic_string<int> al[M];
deque<ll> f[N];

signed main(){
	cin.tie(0)->sync_with_stdio(0);
	cin>>n>>m;
	for(int i=0;i<=n;i++) f[i].resize(m+3);
	for(int i=1;i<=n;i++){
		cin>>c[i]>>v[i];
		al[c[i]]+=i;
		ptot+=v[i];
	}
	for(int i=m;i>=0;i--){
		for(int j=1;j<=n;j++){
			for(int k=1;k<=j;k++) f[j].emplace_front(),f[j].pop_back();
		}
		for(auto id:al[i]){
			ptot-=v[id];
			for(int j=n-1;j>=0;j--){
				for(int k=0;k<=m;k++) f[j+1][k]=max(f[j+1][k],f[j][k]+v[id]);
			}
		}
		for(int j=0;j<=n;j++) ans[i]=max(ans[i],ptot+f[j][m]);
	}
	for(int i=0;i<=m;i++) cout<<ans[i]<<'\n';
	return 0;
}
```

::::

---

### 题解 8：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：priority__queue（UID 1375417）
- 发布时间：2026-11-22 15:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wcuebp6h

前情提要：不是纯暴力

神秘乱搞做法，被 Deepseek 证明了复杂度是错的并卡掉了，但是出题人没想到被我赛时冲过去了。

首先我们注意如果 $c_i$ 很大那么对于大部分 $j$，最多可以选的东西数量较少。

那么这个性质有什么用呢。我们发现这样会导致相邻的 $j$ 的答案会有很大概率相同。

所以我们考虑分治。对于一个区间 $[l,r]$，如果 $ans_l = ans_r$ 那么 $[l,r]$ 内的答案就都是 $ans_l$ 了，否则我们取一个 $mid=\frac{l+r}{2}$ 然后递归去做 $[l,mid]$ 和 $[mid+1, r]$。

最后我们稍微卡一下常就可以在 508ms 内跑过了：

![](https://cdn.luogu.com.cn/upload/image_hosting/czqjcz9l.webp)

（下面那个记录是不跳过价格为 $0$ 的物品的提交记录）

::::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define fir first
#define sec second
template <class TT>
using vc=vector<TT>;

long long f[10005];
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    int n, m;
    cin >> n >> m;
    vc<int> c(n+1);
    vc<long long> v(n+1);
    for(int i=1;i <= n;i++){
        cin >> c[i] >> v[i];
    }
    vc<long long> ans(m+1, -1);
    auto cal=[&](int x){
        if(ans[x] != -1) return;
        memset(f, 0, sizeof(f));
        long long tmp=0;
        for(int i=1;i <= n;i++){
            int cc=max(0, c[i]-x);
            long long cr=v[i];
            if(cc == 0){
                tmp+=cr;
                continue;
            }
            for(int j=m;j >= cc;j--){
                f[j]=max(f[j], f[j-cc]+cr);
            }
        }
        ans[x]=tmp+f[m];
    };
    auto dc=[&](auto&& dc, int l, int r){
        if(r-l+1 <= 2) return;
        else if(ans[l] != ans[r]){
            int mid=(l+r)/2;
            cal(mid);
            if(ans[mid] != ans[l]) dc(dc, l, mid);
            if(ans[mid] != ans[r]) dc(dc, mid, r);
        }
    };
    cal(0); cal(m);
    dc(dc, 0, m);
    long long pre=ans[0];
    for(int i=0;i <= m;i++){
        if(ans[i] == -1) cout << pre << "\n";
        else{
            cout << ans[i] << "\n";
            pre=ans[i];
        }
    }
}
```
::::

---

### 题解 9：AT_abc485_f

- 作者：jojo222（UID 1046434）
- 发布时间：2026-11-22 10:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/58wabjjw

好题。

观察数据范围，发现需要 $O(n^2m)$。

显然做 $m+1$ 次背包是不行的，抛弃这个做法。

然后思考价值 $-1$ 相当于什么。这似乎和个数有关，设选 $a$ 个，价格减了 $b$，$sum\le m$ 两边同时加 $ab$，所以 $sum_0\le m+ab$。

但是最大的价格限制是 $O(nm)$ 的，还是会炸。

那就反向加，现在 $sum_0\le m-ab$，但出现了一个新的问题：减到 $0$ 不能再减了怎么办？

分成 $n+1$ 段，第 $i$ 段处理 $i$ 个价格是 $0$ 的答案。

前 $i$ 个，选 $j$ 个，价格 $k$，已经把 $O(n^2m)$ 用完了。不能做 $n+1$ 次背包 DP，我们只能靠递推。

先按照价格从大到小排序。对于 $i$，需要处理第 $i$ 个是 $1$ 直到第 $i+1$ 个恰好是 $0$。
- 插入第 $i$ 个物品，价格是 $0$。
- 统计答案。
- 整体加价格直到下一个数恰好为 $0$，可以平移 DP 数组（价格加 $a\Delta c$）。

那就做完了。
```cpp
int n, m, sum, f[105][14n];
pii a[105];
vector<int> ans;
signed main()
{
	read(n, m), read(a, n);
	sort(rng(a, n), greater<pii>());
	rep(i, 1, n) sum += a[i].g2;
	rep(i, a[1].g1, m) ans.pb(sum);
	rep(i, 1, n)
	{
		sum -= a[i].g2;
		int x = a[i].g1 - a[i + 1].g1;
		per(j, n, 1)
			rep(k, 0, m)
				f[j][k] = max(f[j][k], f[j - 1][k] + a[i].g2);
		rep(j, 1, x)
		{
			int mx = 0;
			rep(k, 1, n)
				if(j * k <= m)
					mx = max(mx, f[k][m - j * k]);
			ans.pb(mx + sum);
		}
		rep(j, 1, n)
		{
			per(k, m, x * j)
				f[j][k] = f[j][k - x * j];
			per(k, min(m, x * j - 1), 0) f[j][k] = 0;
		}
	}
	reverse(ans.begin(), ans.end());
	for(int x : ans) write(x, '\n');
	return 0;
}
```

---

### 题解 10：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：superl61（UID 320186）
- 发布时间：2026-11-22 18:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dqbb6t78

[ABC485F Big Bridge](https://www.luogu.com.cn/problem/AT_abc485_f)

模拟每个物品减价显然是费时的，考虑倒着做，给每个物品价钱。

首先需要指出一种错误的做法：直接加总价，记 $f_i$ 表示容量为 $i$，最大价值，跑 01 背包。这样是错的，因为第 $i$ 个物品的实际价格最小为 $0$。这启发我们实际总价加了多少跟选了多少个物品有关。故修改定义 $f_{i, j}$ 表示选了 $i$ 个要花钱的物品，容量 $j$，最大价值。

当 $j = m$ 时，所有 $c_i \le m$ 的物品不花钱，其余物品都不能拿，我们根据此将物品分为两个集合 $A, B$。同时由此得到 $f$ 的初始化：$f_{0, j} = 0, f_{i, j} = -\infty$。

当 $j$ 减小时，发生两步操作：

第一步，花的钱变多了，$f_i$ 发生平移：$f_{i, j} = f_{i, j - i}$。

第二步，$A$ 中不符合要求的元素挪到 $B$，新加入 $B$ 的元素做 01 背包。单次是 $O(n \times m)$ 的。

显然这两步不能每次都做。于是我们发现只有当 $j = c_i + 1$ 时才需要做，其余时间只需要统计答案。于是可以做到 $O(n ^ 2 \times m)$ 解决本题。

关于统计答案：也需要平移 $f_i$，欠了多少就平移多少，很好理解。

注意这种需要模拟时间的问题，虽然只在特定时间需要更新，但是一般还是写成枚举时间而不是枚举物品。

```cpp
#include<bits/stdc++.h>
//#include<atcoder/segtree>
#define pb push_back
#define eb emplace_back
#define fi first
#define se second
#define mp make_pair
#define pii pair<int, int>
#define F(i,l,r) for(int i(l); i <= (r); ++ i)
#define G(i,r,l) for(int i(r); i >= (l); -- i)
//#define int ll
using namespace std;
//using namespace atcoder;
using ll = long long;
const ll inf = 1e18;
const int N = 150, M = 1.2e4;
const int mod = 1e9 + 7;
int n, m;
ll f[N][M], as[M], sm = 0;
struct node{
	int c, v;
	bool operator < (const node &other){
		return c < other.c;
	}
}a[N];
void Main(){
	cin >> n >> m;
	F(i, 1, n){
		cin >> a[i].c >> a[i].v;
	}
	sort(a + 1, a + n + 1);
	int ps = n + 1;
	F(i, 1, n){
		if(a[i].c > m){
			ps = i;
			break;
		}
		sm += a[i].v;
	}
	
	F(i, 0, n){
		F(j, 0, m){
			if(i == 0){
				f[i][j] = 0;
			}
			else{
				f[i][j] = -inf;
			}
		}
	}
	F(k, ps, n){
		a[k].c -= m;
		G(i, n - ps + 1, 1){
			G(j, m, a[k].c){
				f[i][j] = max(f[i][j], f[i - 1][j - a[k].c] + a[k].v);
			}	
		}
	}
	int nw = m, p = ps - 1; // A, B的状态
	as[m] = sm;
	G(k, m - 1, 0){
		if(a[p].c == k + 1){
//			printf("k = %d\n", k);
			F(i, 1, n){
				G(j, m, 0){
					if(j > i * (nw - a[p].c + 1)){
						f[i][j] = f[i][j - i * (nw - a[p].c + 1)];
					}
					else{
						f[i][j] = -inf;
					}
				}
			}
			while(a[p].c == k + 1){
				G(i, n, 1){
					G(j, m, 1){
						f[i][j] = max(f[i][j], f[i - 1][j - 1] + a[p].v);
					}
				}
				sm -= a[p].v;
				-- p;
				nw = k;
			}
		}
		F(i, 0, n){
			if(m >= i * (nw - k)){
				as[k] = max(as[k], f[i][m - i * (nw - k)]);
			}
		}
		as[k] += sm;
	}
	F(i, 0, m){
		cout << as[i] << '\n';
	}
	return ;
}
signed main(){
	//	freopen("test.out", "r", stdin);
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	int T;
	T = 1;
//	cin >> T;
	while(T --) Main();
	return fflush(0), 0;
}
```

---

### 题解 11：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：good163（UID 1236589）
- 发布时间：2026-11-22 15:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xy1p6hq2

当过桥次数为 $x$ 次时，物品价格 $c_i \le x$ 的价格变为 $0$，由于 $v_i \ge 1$ 所有把这部分全选一定是最优的。若物品价格 $c_i >x$，则其价值变为 $c_i-x$。

考虑倒序做背包。定义 $dp_{x,i,j}$ 为过桥次数为 $x$ 时，总共选了 $i$ 件价值 $>0$ 的物品，物品价格之和不超过 $j$ 的最大价值和。相邻两个 $x$ 的转移为 $dp_{x,i,j}=dp_{x+1,i,j-i}$，对于价格为 $x$ 的物品，当过桥次数为 $x-1$ 时他们的价格就会变成 $1$，因此需要向背包加入这些物品。加入一个价值为 $v$ 的物品的转移为 $dp_{x,i,j}=\max(dp_{x,i,j},dp_{x,i-1,j-1}+v$，也就是一个普通的 0/1 背包转移。这样就可以 $O(nm^2)$ 做。

但我们注意到上面的做法会 T，考虑优化。对于向背包加入物品的时间复杂度为 $O(n^2m)$，不会超时，所以考虑优化相邻两个 $x$ 的转移这部分。

我们主要到对于固定的 $i$，$j$ 的转移恰好是整体偏移 $j$，所以我们可以维护这个整体偏移量。但这个整体偏移量可能很大，数组开不够，所以需要使用循环数组维护。我们维护数组的第一个值的位置 $head_i$，每一次偏移都将 $head_i-j$ 从而维护偏移。注意要清空偏移后的前 $i$ 个值，因为这些值其实是偏移后大于 $m$ 的位置的值，不满足要求。

通过偏移量，我们可以将相邻转移部分优化为 $O(n^2m)$，因此总时间复杂度为 $O(n^2m)$。

[提交记录](https://atcoder.jp/contests/abc485/submissions/81028806)

---

### 题解 12：题解：AT_abc485_f [ABC485F] Big Bridge

- 作者：_Moon2012_（UID 910709）
- 发布时间：2026-11-22 10:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/74u1l6ux

### 题目大意
有 $N$ 件商品，第 $i$ 件的初始价格为 $c_i$、价值为 $v_i$。每过桥一次，所有价格大于 $0$ 的商品的价格减少 $1$。对每个经过次数 $j = 0, 1, ... , M$，求价格总和不超过 $M$ 时能取得的最大总价值。

#### 题目标签
背包问题，偏移量

#### 思路
按初始价格从大到小排序。遍历考虑当前处理到的价格 $c$，同时 $c$ 也是当前过桥次数，此时该物品恰好免费，$dp[k][w]$ 表示从已处理商品中选 $k$ 件、其相对价格偏移总和为 $w$ 时的最大价值。定义相对价格偏移为商品初始价格减去当前价格 $c$。

处理一件商品时，用 $01$ 背包更新 $dp$。设下一个更低的初始价格为 $nxt$。对于 $j \in [nxt, c)$，价格至少为 $c$ 的商品仍需付费，而初始价格不超过 $nxt$ 的商品此时已经免费，可以全部选取，价值为后缀和 $suf[i + 1]$。

当从价格 $c$ 的区间移动到下一个价格 $nxt$ 时，当前价格初始量降低了 $d = c - nxt$。那么对于每选择一件已处理商品，价格都会增长，也就是相对偏移都会增加 $d$，因此选 $k$ 件的状态整体向右移动 $kd$。只需要倒序遍历容量并平移 $dp[k]$ 即可更新。

若从已处理商品中选 $k$ 件，它们当前价格之和等于偏移总和加上 $k(c - j)$。所以查询 $dp[k][w]$ 时，剩余可用偏移容量为 $M - k(c - j)$。枚举 $k$ 并取最大值，就得到当前 $j$ 的答案。

时间复杂度：$O(N^2M)$，空间复杂度：$O(NM)$。

#### 参考代码
```cpp
void solve()
{
    int n, m;
    cin >> n >> m;
    vector<PII> a(n + 2);
    vector<int> suf(n + 2), ans(m + 1);
    for (int i = 1; i <= n; ++i)
    {
        cin >> a[i].first >> a[i].second;
    }
    sort(a.begin() + 1, a.begin() + n + 1, greater<>());
    for (int i = n; i >= 1; --i)
    {
        suf[i] = suf[i + 1] + a[i].second;
    }
    for (int j = a[1].first; j <= m; ++j)
    {
        ans[j] = suf[1];
    }
    vector<vector<int>> dp(n + 1, vector<int>(m + 1, -inf));
    dp[0].assign(m + 1, 0);
    for (int i = 1; i <= n; ++i)
    {
        auto [c, v] = a[i];
        for (int k = i; k >= 1; --k)
        {
            for (int w = 0; w <= m; ++w)
            {
                dp[k][w] = max(dp[k][w], dp[k - 1][w] + v);
            }
        }
        int nxt = a[i + 1].first;
        if (nxt == c)
        {
            continue;
        }
        for (int j = nxt; j < c; ++j)
        {
            int mx = 0;
            for (int k = 0; k <= i && k * (c - j) <= m; ++k)
            {
                mx = max(mx, dp[k][m - k * (c - j)]);
            }
            ans[j] = suf[i + 1] + mx;
        }
        if (i == n)
        {
            break;
        }
        int d = c - nxt;
        for (int k = 1; k <= i; ++k)
        {
            int p = k * d;
            for (int w = m; w >= 0; --w)
            {
                dp[k][w] = (w >= p ? dp[k][w - p] : -inf);
            }
        }
    }
    for (int i = 0; i <= m; ++i)
    {
        cout << ans[i] << endl;
    }
}
```

---

