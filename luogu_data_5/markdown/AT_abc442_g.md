# AT_abc442_g [ABC442G] Lightweight Knapsack

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 贪心, 三分, 排序, 反悔贪心
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc442_g

## 题目描述

有 $N$ 种物品。第 $i$ 种物品的重量为 $W_i$，价值为 $V_i$，你拥有该种物品的数量为 $K_i$。

从这 $K_1+\dots+K_N$ 个物品中选择若干个（可以为零个），在总重量不超过 $C$ 的前提下，求所选物品的最大总价值。

## 输入格式

输入从标准输入按以下格式给出：

> $N$ $C$
> 
> $W_1$ $V_1$ $K_1$
> 
> $W_2$ $V_2$ $K_2$
> 
> $\vdots$
> 
> $W_N$ $V_N$ $K_N$

**限制条件**
- $1 \le N \le 2 \times 10^5$
- $1 \le C \le 2 \times 10^9$
- $\color{red}{1 \le W_i \le 3}$
- $1 \le V_i \le 10^9$
- $1 \le K_i \le 10^9$
- 所有输入值均为整数。

## 输出格式

打印答案。

## 样例

### 样例输入 #1

```text
4 7
3 5 5
1 2 4
2 7 1
2 1 2
```

### 样例输出 #1

```text
16
```

### 样例输入 #2

```text
2 1
3 442 442
2 442 442
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
15 913575467
1 60505998 818008580
2 121011861 138996221
3 181517958 501899080
1 60506027 840594328
3 181517875 350034067
1 60505924 155374934
3 181517816 910748511
1 60506042 545531545
3 181517877 797829355
3 181517837 164163676
1 60505894 353195922
1 60505912 954291757
1 60506022 160449218
3 181517873 404011431
1 60506043 782177068
```

### 样例输出 #3

```text
55276836358648682
```

## 提示

**样例 1 解释**

如果你选择 $1$ 个第 $1$ 种物品、$2$ 个第 $2$ 种物品和 $1$ 个第 $3$ 种物品，总重量为 $3 \times 1 + 1 \times 2 + 2 \times 1 = 7 \ (\le C)$，总价值为 $5 \times 1 + 2 \times 2 + 7 \times 1 = 16$，这是可能的最大值。

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：我要没做过清仓甩卖还真不会这个G

- 作者：Igunareo（UID 841638）
- 发布时间：2026-01-24 22:33
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/z12l44qo

**update on 2026/1/25 22:09**  
代码被叉了，已修复。  
绷，做法本身没什么问题，但是多重背包我写挂了，这样数据都能放我过？开玩笑的吧。  
原来写挂的部分放代码里了。  
感谢 [Re_incarnation
](https://www.luogu.com.cn/user/88847) 大神指出的错误。  
对拍随了上万组，不至于再挂了吧，如果有问题欢迎继续叉。

**update on 2026/1/25 23:35**  
被质疑正确性有误，严肃加班添加贪心正确性证明。  
但是怎么题解区还有同做法正确性证明没写的，急了，那我这算啥啊？

这题做法好像很多，看到有三分套三分套二分过了的大神，那我觉得我的做法还挺正常。

看完题目之后一秒想到清仓甩卖的子问题，不同的是那个题重量最大是 $2$，这个题重量最大是 $3$，那这谁想分讨谁分讨去，反正我放弃了分讨。

思考一下按性价比直接贪为什么是错的，就是因为会选一些性价比高的小物品，然后导致最后背包空间不够选一些性价比低一点但是总价值大的大物品，只能空着或者选性价比特别低的小物品，尝试去考虑反悔贪心错掉的这部分。

清仓甩卖在最大重量为 $2$ 的时候有且只有一种情况会错，就是最后选了个性价比高的 $1$ 导致没法选性价比低点 $2$ 了，需要拿 $2$ 换出来两个。

最大重量为 $3$ 的时候错误情况很多，谁想分讨谁分讨去。

观察到直接贪在大部分是对的，贪心方案和正确选择方案差距不会很大。

感性理解是因为你反悔拿出来几个物品之后，背包空间剩余很多的时候，可以放入大低性价比的物品空间已经被腾出来了，继续取出也找不到更优的利用法，剩下的再拿出来没意义了。

**正确性严格证明如下：**

考虑对比直接贪心和正确选择方案不同部分，下面提到的贪心方案和正确选择方案均指不同部分，相同部分略去不影响正确性。

正确选择方案的物品性价比一定不高于贪心得出的物品性价比，贪心性价比正确选择方案低的物品当做空置部分，这么做只会使贪心方案更劣，不影响正确性。

所以正确选择方案的物品总重大于贪心方案物品总重，不然后者性价比高，总重不低，显然更优。

同时满足贪心方案物品重量与空置部分物品重量和等于正确方案物品重量，理由显然。

一定任何不存在贪心方案的物品子集重量总和等于正确方案的物品子集重量总和，否则由于前者性价比不低于后者，前者替换后者一定不劣。

记贪心方案物品子集重量和构成的非重集为 $S$，正确方案物品子集和构成的非重集为 $T$，不然变成长难句绕口令了。

所以 $S\cap T =\empty$ 且 $\max_{u\in S}u\le \max_{v\in T}v$。

因此 $S$ 的值域连续段长度最大值小于等于 $3$，否则由于单个物品最大重量为 $3$，且 $\max_{u\in S}u\le \max_{v\in T}v$，则 $S\cap T =\empty$ 一定不成立。

那么 $\max_{u\in S}u\le 5$，极限是 $S=\{2,3,5\}$，显然构造不出更优方案，也就是说贪心方案物品重量和极限是 $5$。

物品全部选完的情况时贪心正确，否则空置部分大小最多为 $2$。

那么不同部分重量即 $\max_{v\in T}v$ 理论最大值为贪心方案物品重量加空置部分重量即 $5+2=7$，但是由于 $\max_{u\in S}u=5$ 时 $S=\{2,3,5\}$，此时 $T$ 无解，所以 $\max_{v\in T}v$ 实际极限值为 $6$，即不同部分重量最大为 $6$。

证毕。

所以做法是先直接贪，然后跑两个大小为 $V$ 的小背包，分别对应取出 $i$ 重量的最小花费和放入 $i$ 重量的最大收益，然后枚举不同部分重量 $i$，对答案取最大值。

需要注意的是原先剩余的空间是可以 $0$ 花费用的。

我赛时没证正确性，用的 $V=30$，但是其实 $V=6$ 就足够了。

代码如下。

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 200005
using namespace std;
struct Ty{
	int u,v,w;
	bool operator <(const Ty a)const{
		if(v*a.w!=a.v*w)return v*a.w>a.v*w;
		else return v>a.v;
	}
}x[N];
int y[N],f[35],g[35];
signed main(){
	int n,m;
	scanf("%lld%lld",&n,&m);
	for(int i=1;i<=n;i++)scanf("%lld%lld%lld",&x[i].w,&x[i].v,&x[i].u);
	sort(x+1,x+n+1);
	int res=0;
	for(int i=1;i<=n;i++){
		y[i]=min(x[i].u,m/x[i].w);
		res+=y[i]*x[i].v;
		m-=y[i]*x[i].w;
	}
	for(int i=0;i<=30;i++)f[i]=1e16;
	for(int i=0;i<=min(30ll,m);i++)f[i]=0;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=min(3ll,y[i]);j++)for(int k=30;k>=x[i].w;k--)f[k]=min(f[k],f[k-x[i].w]+x[i].v);
		for(int j=1;j<=min(3ll,x[i].u-y[i]);j++)for(int k=30;k>=x[i].w;k--)g[k]=max(g[k],g[k-x[i].w]+x[i].v);
		/*原来假掉的长这样
		for(int j=1;j<=min(3ll,y[i]);j++)for(int k=30;k>=x[i].w*j;k--)f[k]=min(f[k],f[k-x[i].w*j]+j*x[i].v);
		for(int j=1;j<=min(3ll,x[i].u-y[i]);j++)for(int k=30;k>=x[i].w*j;k--)g[k]=max(g[k],g[k-x[i].w*j]+j*x[i].v);*/
	}
	int ans=0;
	for(int i=0;i<=30;i++)ans=max(ans,res-f[i]+g[i]);
	printf("%lld\n",ans);
	return 0;
}

```

---

### 题解 2：题解：AT_abc442_g [ABC442G] Lightweight Knapsack

- 作者：deepthinker（UID 1017740）
- 发布时间：2026-01-25 22:15
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/klehcz80

纪念第 n 次 AK abc。
### 思路
重量只有三种，这是关键突破口。

物品数量可以很大（$10^9$），不能直接 DP。

对于同重量物品，我们显然优先选价值高的。

主要思路
我们将物品按重量分成三组：

重量 1 的物品组 $g1$

重量 2 的物品组 $g2$

重量 3 的物品组 $g3$

对于每组，我们按价值从高到低排序，并计算前缀和，这样可以快速求出取某个数量的物品能获得的最大价值。

### 具体方法
预处理每组物品，按价值降序排序，计算前缀数量和前缀价值，然后用三分搜索：

+ 设我们取 $x$ 个重量为 3 的物品，则：花费重量：$3x$剩余容量：$R = C - 3x$，问题转化为：用容量 $R$ 装重量 1 和 2 的物品，求最大价值。

+ 对于容量 $R$，设我们取 $y$ 个重量为 2 的物品，则：

花费重量：$2y$

剩余容量：$R - 2y$

这个容量全装重量 $1$ 的物品。

总价值 = $g2.gs(y) + g1.gs(R - 2y)$

由于 $g1.gs()$ 和 $g2.gs()$ 都是凹函数（离散意义下），我们可以在 $y$ 的取值范围 $[0, \min(g2.tc, R/2)]$ 内进行三分搜索，找到最优的 $y$。

外层三分搜索
同样，$F(x) = g3.gs(x) + G(R)$ 在 $x$ 的取值范围 $[0, \min(g3.tc, C/3)]$ 内也是凹函数，我们可以再次使用三分搜索找到最优的 $x$。

其中：

`Gp.bd()`: 对组内物品排序并计算前缀和。

`Gp.gs(x)`: 快速计算取前 $x$ 个物品的总价值。

`G(R)`: 求解容量 $R$ 下重量 1 和 2 物品的最优组合。

`F(x)`: 求解取 $x$ 个重量 3 物品时的总价值。
### 注意！
使用 vector 存储物品，排序后计算前缀和。

三分搜索时注意整数处理，搜索区间缩小到足够小后暴力枚举。

注意 long long 类型，避免溢出。

---

### 题解 3：题解：AT_abc442_g [ABC442G] Lightweight Knapsack

- 作者：炸鸡块君（UID 152075）
- 发布时间：2026-01-26 14:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4l0uz913

### ABC442G 题解

本题的三分做法应该是纯错的，因为函数里应该是可以出现“平台”的。这里主要介绍官解的做法。

首先假设最后分别选了 $6k_1+r_1$, $3k_2+r_2$, $2k_3+r_3$ 个 $w_i=1,2,3$ 的物品（也就是把所选物品数写成重量为 $6$ 的组加上余数的形式），则我们枚举 $r_1,r_2,r_3$ 并贪心地求出在这组 $r$ 下的最大价值方案，就能不漏地考虑到答案。

具体算法如下：

- 枚举 $r_1\in[0,6), r_2\in [0,3), r_3\in [0,2)$；
- 选择 $w_i=1$ 中最贵的前 $r_1$ 个；
- 选择 $w_i=2$ 中最贵的前 $r_2$ 个；
- 选择 $w_i=3$ 中最贵的前 $r_3$ 个；
- 将剩余物品打包成重量为 $6$ 的新物品，要用价值、个数的 pair 来存储才不超时。
    - 例如，$w_i=1$ 中原有 $34$ 个 $v_i=4$ 的物品、$3$ 个 $v_i=3$ 的物品；
    - 则得到以下两个新物品 pair：$(24, 5)$ 和 $(22, 1)$。之中 $24=6\times 4,22=4\times 4 + 2\times 3$；
    - 最后多出来的一个 $v_i=3$ 的物品不用考虑、扔掉即可，因为选了这个物品的情况会在对应的 $r_1$ 处被枚举到。

参考代码如下（主要难写的是打包的 `merge` 函数，要想清楚上面提到的重量为 $6$ 的新物品是由原始输入中多件物品拼成的情况要怎么写逻辑）：

```c++
#include<bits/stdc++.h>
using namespace std;
#define fs first
#define sc second
typedef long long ll;
typedef pair<ll,ll> pii;
ll n,c,w[200010],v[200010],k[200010];
vector<pii> a[4];
// 对于vector a，前 off 大必须选，g 个一组的组成新物品
// tp 存前 off 大之和，ret 以 pair 的形式存储新的物品 
void merge(vector<pii> a,ll off,ll g,ll& tp,vector<pii>& ret){
	ll lnum=0,lsum=0;
	for(pii pr:a){
		if(off){
			ll num=min(pr.sc,off);
			pr.sc-=num;
			off-=num;
			tp+=num*pr.fs;
		}
		if(pr.sc){
			if(lnum){
				ll num=min(g-lnum,pr.sc);
				pr.sc-=num;
				lnum+=num;
				lsum+=num*pr.fs;
				if(lnum==g){
					ret.push_back({lsum,1});
					lnum=lsum=0;
				}
			}
			if(pr.sc>=g){
				ret.push_back({pr.fs*g,pr.sc/g});
				pr.sc%=g;
			}
			lnum+=pr.sc;
			lsum+=pr.sc*pr.fs;
		}
	}
}
int main(){
	cin>>n>>c;
	for(int i=1;i<=n;i++){
		cin>>w[i]>>v[i]>>k[i];
		a[w[i]].push_back({v[i],k[i]});
	}
	for(int j=1;j<=3;j++){
		sort(a[j].begin(),a[j].end());
		reverse(a[j].begin(),a[j].end());
	}
	ll ans=0;
	for(int r1=0;r1<6;r1++){
		for(int r2=0;r2<3;r2++){
			for(int r3=0;r3<2;r3++){
				ll cnow=c-r1-r2*2-r3*3;
				if(cnow<0)	continue;
				cnow/=6;
				ll tmp=0;
				vector<pii> ret;
				merge(a[1],r1,6,tmp,ret);
				merge(a[2],r2,3,tmp,ret);
				merge(a[3],r3,2,tmp,ret);
				sort(ret.begin(),ret.end());
				reverse(ret.begin(),ret.end());
				for(pii pr:ret){
					ll num=min(cnow,pr.sc);
					tmp+=pr.fs*num;
					cnow-=num;
				}
//				cout<<r1<<" "<<r2<<" "<<r3<<" "<<tmp<<"\n";
				ans=max(ans,tmp);
			}
		}
	}
	cout<<ans<<"\n";
	return 0;
}

```

---

### 题解 4：一去那地方

- 作者：Loop1st（UID 766517）
- 发布时间：2026-01-25 19:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/76f28yov

来讲一下官解。

如果 $K_i = 1$ 就是 CF808E，那题有神秘 DP 做法，感兴趣的可以去看看。

对于这题，肯定是要贪心的。有个显然的事情就是如果我们记重量为 $w$ 的物品选了 $F_w$ 个，那么我们肯定要贪心地选取 $v$ 最大的那 $F_w$ 个。

其次，我们可以将 $6$ 个 $w = 1$ 的物品，或 $3$ 个 $w = 2$ 的物品，或 $2$ 个 $w = 3$ 的物品合并成一个 $w = 6$ 的物品，合并带来的好处就是，我们不需要跑背包了，而是可以直接贪心地选取，因为 $w$ 都是相同的。

但是现在问题是 $F_1$ 不一定是 $6$ 的倍数， $w = 2, 3$ 同理，所以可能会有多出来的物品。无妨，我们假设 $F_i \equiv R_i \pmod{\frac{6}{i}}$，即 $F_1 \equiv R_1 \pmod 6$，$F_2 \equiv R_2 \pmod 3$，$F_3 \equiv R_3 \pmod 2$，那么我们优先把 $v$ 前 $R_i$ 大的拿出来，剩下的合并即可。时间复杂度 $\mathcal{O}(n \log nC)$，其中 $C = \prod\limits_{i=1}^3 \frac{6}{i} = 36$。

~~~cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
// typedef __int128 i128;
typedef pair<ll, ll> pll;
const int N = 2e5 + 10, mod = 998244353;
template<typename T>
void dbg(const T &t) { cout << t << endl; }
template<typename Type, typename... Types>
void dbg(const Type& arg, const Types&... args) {
    cout << arg << ' ';
    dbg(args...);
}
namespace Loop1st {
int n;
ll c, ans;
pair<ll, vector<pll>> merge(vector<pll> ls, int r, int g) { // 去掉最后 r 个，剩下的每 g 个合并成一组
    ll t = 0;
    while (r && !ls.empty()) {
        auto [v, k] = ls.back();
        if (k > r) { t += v * r; ls.back().second -= r; break; }
        t += v * k;
        r -= k;
        ls.pop_back();
    }
    vector<pll>res;
    ll cnt = 0, sum = 0;
    while (!ls.empty()) {
        auto [v, k] = ls.back();
        ls.pop_back();
        if (cnt) {
            if (cnt + k < g) {
                cnt += k;
                sum += v * k;
                continue;
            }
            k -= g - cnt;
            sum += v * (g - cnt);
            res.emplace_back(sum, 1);
            cnt = sum = 0;
        }
        if (k >= g) res.emplace_back(v * g, k / g);
        cnt = k % g;
        sum = v * cnt;

    }
    return {t, res};
}
void main() {
    vector<vector<pll>> ls(4);
    cin >> n >> c;
    for (int i = 0; i < n; i++) {
        ll w, v, k; cin >> w >> v >> k;
        ls[w].emplace_back(v, k);
    }
    for (int w = 1; w <= 3; w++) sort(ls[w].begin(), ls[w].end());
    for (int p = 0; p < 6; p++) {
        auto [t1, g1] = merge(ls[1], p, 6);
        for (int q = 0; q < 3; q++) {
            auto [t2, g2] = merge(ls[2], q, 3);
            for (int r = 0; r < 2; r++) {
                // dbg("###", p, q, r);
                auto [t3, g3] = merge(ls[3], r, 2);
                ll m = c - p - q * 2 - r * 3;
                if (m < 0) continue;
                m /= 6;
                ll sum = t1 + t2 + t3;
                auto g = g1;
                g.insert(g.end(), g2.begin(), g2.end());
                g.insert(g.end(), g3.begin(), g3.end());
                sort(g.begin(), g.end());
                while (!g.empty()) {
                    auto [v, k] = g.back();
                    if (k >= m) { sum += v * m; break; }
                    m -= k;
                    sum += v * k;
                    g.pop_back();
                }
                ans = max(ans, sum);
            }
        }
    }
    cout << ans << '\n';
}

}
int main() {
    // freopen("data.in", "r", stdin);
    // freopen("data.out", "w", stdout);
    ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
    int T = 1;
    // cin >> T;
    while (T--) Loop1st::main();
    return 0;
}
~~~

---

### 题解 5：题解：AT_abc442_g [ABC442G] Lightweight Knapsack

- 作者：xz001（UID 674967）
- 发布时间：2026-01-25 15:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/hmlj0peo

我们先贪心的选择一波。

然后你成功的把所有商品分成了两个集合，你选过的和没有选过的，中间那个选了一半的直接分裂开就行。

然后你发现这样可能不是最优的，如果去掉一些选过的而选择一些没有选过的可能更优。

因为 $W_i\le 3$，所以这个过程中涉及到的商品重量不会太大，事实上 $10$ 就可以过，场上为了保险选择了 $100$。

代码：https://atcoder.jp/contests/abc442/submissions/72704463

---

### 题解 6：题解：AT_abc442_g [ABC442G] Lightweight Knapsack

- 作者：liruixiong0101（UID 705526）
- 发布时间：2026-01-25 11:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zdf4t225

这是一个多重背包问题，但是背包容量很大，不好直接 dp，所以我们考虑贪心。

我们直接选性价比最高的物品，选到不能选为止（就算后面有性价比更低，但是可以选的物品也不选了），这个贪心显然是假的。但是我们注意到一个很关键的条件 $1\le W_i\le 3$，这说明假贪心得到的方案和最优方案相差不多。

所以我们考虑先做一遍这个假贪心，再调整。由于调整数量不多，直接暴力枚举调整方案（例如将 1、1 换成 3 或将 2 换成 3），求出这些调整方案得到的最大权值就可以了。

证明你就考虑如果同样重量的物品被选了 $6$ 次，那么肯定没有必要换成性价比更低的物品了，所以每个重量的物品调整的次数肯定小于 $6$，调整方案也就最多只有 $12^3$ 个。

---

个人感觉这道题的思路和 CSP-S2025T1、NOIP2025T1 类似。

---

### 题解 7：题解：AT_abc442_g [ABC442G] Lightweight Knapsack

- 作者：Kevin911（UID 632131）
- 发布时间：2026-01-25 17:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9upbpppp

下文代价指 $w$，价值指 $v$。
### Hint
把多个代价不同的物品打包，搞成代价相同的。

## 思路
第一反应是背包dp，但自我感觉贪心思路更顺。

注意到，$6$ 个代价为 $1$ 的，或是 $3$ 个代价为 $2$ 的，或是 $2$ 个代价为 $3$ 的打包起来，可以形成一个代价为 $6$ 的物品，称这个新物品的价值为子物品的价值之和。

先对每种代价的物品排序。考虑枚举每种代价物品选择个数模 $$\frac{6}{x}$$ 的余数，其中 $x$ 为代价。然后模拟三个队列每次从每个队取最大的 $6$ 个，选最大的打包。选定队列后，如果队首物品多于 $6$ 个，就在队首一直取。否则暴力取前 $6$ 个。

实现的比较麻烦，可以参考代码。

```cpp
#include<bits/stdc++.h>
#define int long long
#define pii pair<int,int>
using namespace std;
const int maxn=2e5+10,inf=2e18;
int n,c,s1,s2,ans,sum;
int w[maxn],v[maxn],k[maxn],fir[4],num[4],numm[4];
vector<pii> a[4],aa[4];
bool cmp(pii x,pii y)
{
	return x.first>y.first;
}
void del(int x)
{
	sum+=a[x][fir[x]].first,a[x][fir[x]].second--,num[x]--;
	if(!a[x][fir[x]].second) fir[x]++;
}
int get(int x)
{
	if(num[x]<6/x) return -inf;
	int s=0,cnt=0;
	for(int i=fir[x];i<a[x].size();i++)
		for(int j=1;j<=a[x][i].second;j++)
		{
			s+=a[x][i].first,cnt++;
			if(cnt==6/x) return s;
		}
}
void solve(int x)
{
	for(int a1=0;a1<=min(numm[1],5ll);a1++)
		for(int a2=0;a2<=min(numm[2],2ll);a2++)
			for(int a3=0;a3<=min(numm[3],1ll);a3++)
			{
				sum=0;
				if((c-(a1+a2*2+a3*3)%6+6)%6!=x) continue;
				int rst=c-(a1+a2*2+a3*3);
				if(rst<0) continue;
				for(int i=1;i<=3;i++) a[i]=aa[i],num[i]=numm[i],fir[i]=0;
				for(int i=1;i<=a1;i++) del(1);
				for(int i=1;i<=a2;i++) del(2);
				for(int i=1;i<=a3;i++) del(3);
				while(rst>=x+6)
				{
					int v1=get(1),v2=get(2),v3=get(3),mx=max(max(v1,v2),v3);
					if(mx==-inf) break;
					if(mx==v1)
					{
						if(a[1][fir[1]].second>=6)
						{
							int t=min(rst/6,a[1][fir[1]].second/6);
							sum+=t*a[1][fir[1]].first*6,rst-=t*6,a[1][fir[1]].second-=t*6,num[1]-=t*6;
							if(!a[1][fir[1]].second) fir[1]++;
						}
						else
						{
							for(int i=1;i<=6;i++) del(1);
							rst-=6;
						}
						continue;
					}
					if(mx==v2)
					{
						if(a[2][fir[2]].second>=3)
						{
							int t=min(rst/6,a[2][fir[2]].second/3);
							sum+=t*a[2][fir[2]].first*3,rst-=t*6,a[2][fir[2]].second-=t*3,num[2]-=t*3;
							if(!a[2][fir[2]].second) fir[2]++;
						}
						else
						{
							for(int i=1;i<=3;i++) del(2);
							rst-=6;
						}
						continue;
					}
					if(mx==v3)
					{
						if(a[3][fir[3]].second>=2)
						{
							int t=min(rst/6,a[3][fir[3]].second/2);
							sum+=t*a[3][fir[3]].first*2,rst-=t*6,a[3][fir[3]].second-=t*2,num[3]-=t*2;
							if(!a[3][fir[3]].second) fir[3]++;
						}
						else
						{
							for(int i=1;i<=2;i++) del(3);
							rst-=6;
						}
						continue;
					}
				}
				ans=max(ans,sum);
			}
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>c;
	for(int i=1;i<=n;i++) cin>>w[i]>>v[i]>>k[i],a[w[i]].push_back({v[i],k[i]}),num[w[i]]+=k[i];
	for(int i=1;i<=3;i++) sort(a[i].begin(),a[i].end(),cmp),aa[i]=a[i],numm[i]=num[i];
	for(int i=0;i<=5;i++) solve(i);
	cout<<ans;
}
```

---

### 题解 8：题解：AT_abc442_g [ABC442G] Lightweight Knapsack

- 作者：Ethan812820（UID 1112010）
- 发布时间：2026-01-25 16:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sb0dxqd4

由于 $W_i$ 较小，考虑贪心。我们可以按照价值与体积之比从大到小排序，对于当前的元素能装就装，当第一次出现装不下的情况时在该处做好标记，退出循环。  
这时有三种情况：  
- 背包装满或能装下所有物品。皆大欢喜的情况，直接输出即可。
- 剩余 $1$ 的体积。考虑拿出体积为 $k$ 的物品，再放入体积为 $k+1$ 的物品（$k$ 可以为 $0$）。拿出的物品在标记之前，放入的在标记之后。我们将体积为 $1,2,3$ 的物品称为1型，2型，3型物品，则有以下几种情况：放入一个1型；拿出一个1型再放入一个2型；拿出一个2型再放入一个3型；拿出两个1型再放入一个3型；拿出一个3型再放入两个2型。取最优解即可。
- 剩余 $2$ 的体积。同理，有以下几种情况：放入两个1型；放入一个2型；拿出一个1型再放入一个3型；拿出一个2型再放入一个1型和一个3型；拿出两个2型再放入两个3型。

注意拿出时要判断背包里有没有对应数量的该型物品，如果没有则跳过这种情况。放入时不用特殊判断，如果没有则看成价值为 $0$ 即可。    

[AC记录](https://atcoder.jp/contests/abc442/submissions/72746050)  
代码细节非常多。注意答案最大可能为 $2 \times 10^{18}$。

---

### 题解 9：AT_abc442_g [ABC442G] Lightweight Knapsack 题解

- 作者：Iris_Aurora（UID 319214）
- 发布时间：2026-01-25 12:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/92hyhg5z

纪念我第二次 AK ABC，以及为什么我第一眼幻视选课啊？？？

发现 $W_i$ 的值域很小所以我们按值域分类后降序排序，计算前缀和数组表示选前 $i$ 种的价值和数量。

然后我们发现对于每个 $W_i$，价值对于选择的数量来说都是凸函数。

所以我们可以三分套三分计算可以取到的最大价值，

（第一个三分枚举 $W_i=3$ 的物品数量，第二个三分枚举 $W_i=2$ 的数量）。

以及考场上一直 WA 5个点直到把 `r-l>=6` 改成了 `r-l>=100` 就过了（大概是因为这个函数是非严格凸性的所以多个相邻且相等的值可能会被我错误地缩掉）。

附上赛时代码：

```c++
#include<bits/stdc++.h>
#define FL(i,a,b) for(__int128 i=(a);i<=(b);i++)
#define FR(i,a,b) for(__int128 i=(a);i>=(b);i--)
#define __int128 long long
#define ull unsigned long long
#define ld long double
#define PII pair<__int128,__int128>
using namespace std;
const __int128 MAXN = 2e5 + 10;
const __int128 inf = 0x3f3f3f3f3f3f3f3f;

__int128 n,C,ans=0;
__int128 Cnt[4]; 
vector<PII>E[4],Pr[4];

inline __int128 read(){
	__int128 x=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9'){
		if(c=='-') f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9') x=(x<<3)+(x<<1)+c-'0',c=getchar();
	return x*f;
}
inline void print(__int128 x){
	if(x>9) print(x/10);
	putchar((char)(x%10+'0'));
}

__int128 Get(__int128 w,__int128 k){
	if(E[w].empty()||k<=0) return 0;
	if(k>=Cnt[w]) return Pr[w].back().second;
	__int128 p=lower_bound(Pr[w].begin(),Pr[w].end(),(PII){k+1,0})-Pr[w].begin()-1;
	return Pr[w][p].second+(k-Pr[w][p].first)*E[w][p].first;
}

__int128 check(__int128 mid,__int128 tot){
	return Get(2,mid)+Get(1,tot-mid*2);
}

__int128 Check(__int128 mid,__int128 tot){
	__int128 rem=tot-mid*3,mx=0;
	__int128 l=0,r=min(Cnt[2],rem/2);
	while(r-l>=100){
		__int128 mid1=l+(r-l)/3,mid2=r-(r-l)/3;
		if(check(mid1,rem)<check(mid2,rem)) l=mid1;
		else r=mid2;
	}
	FL(i,l,r) mx=max(mx,check(i,rem));
	return Get(3,mid)+mx;
}

signed main(){
	n=read(),C=read();
	FL(i,1,n){
		__int128 w,v,k;
		w=read(),v=read(),k=read();
		E[w].push_back({v,k});
	}
	FL(w,1,3){
		sort(E[w].begin(),E[w].end(),greater<PII>());
		__int128 cnt=0,now=0;
		Pr[w].push_back({0,0});
		for(auto i:E[w]){
			__int128 v=i.second;
			if(cnt+v>=C) v=C-cnt;
			cnt+=v;
			now+=v*i.first;
			Pr[w].push_back({cnt,now});
			if(cnt>=C) break; 
		}
		Cnt[w]=cnt;
	} 
	__int128 l=0,r=min(Cnt[3],C/3);
	while(r-l>=100){
		__int128 mid1=l+(r-l)/3,mid2=r-(r-l)/3; 
		if(Check(mid1,C)<Check(mid2,C)) l=mid1;
		else r=mid2;
	}
	FL(i,l,r) ans=max(ans,Check(i,C));
	print(ans);
} 
```

---

### 题解 10：题解：AT_abc442_g [ABC442G] Lightweight Knapsack

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-01-26 09:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u12cao84

赛时没做出来，赛后补题。

如果所有物品重量相同，则从大往小取最优，然而这里物品重量可以取 $1\sim 3$ 三种。考虑如何统一重量。

想到分组。把相同重量的物品按价值降序排序。然后，$6$ 个重量为 $1$ 的物品，$3$ 个重量为 $2$ 的物品或 $2$ 个重量为 $3$ 的物品绑成一个重量为 $6$ 的物品。**这里的绑可能绑不同种类物品**，因此绑的过程非常复杂，详见注释。

但是选的物品可能不能刚好绑完，可能有余下的，但每种重量物品余下的个数种类非常有限（只有 $2\times 3\times 6=36$ 种），可以直接暴力枚举每种重量余下多少个，然后先给余下的物品按价值降序分配，再做上面的捆绑即可。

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
int n,m,v[N],w[N],c[N],r;
inline int choose(vector<pr>&h,int c){ // 选最多 c 个物品，h 为已按价值降序排序的(价值，个数)对 vector
	int res=0;
	for(auto &i:h){ // 枚举物品
		int &val=i.fi,&cnt=i.se;
		if(c>=cnt){ // 能选完
			res+=val*cnt,c-=cnt,cnt=0; // 选完
		}
		else{ // 选不完
			res+=c*val; // 能选多少选多少
			cnt-=c;
			break; // 结束
		}
	}
	return res;
}
inline vector<pr>hb(vector<pr>h,int d){ // 捆绑物品为大小为 d 的包
	vector<pr>r; 
	int x=0,xc=0; // x 为正在形成的包的价值，xc 为其物品个数
	for(auto i:h){ // 枚举物品
		int &val=i.fi,&cnt=i.se;
		if(xc+cnt<d){ // 不够一包
			xc+=cnt; // 加入正在形成的包
			x+=cnt*val;
		}else{
			r.emplace_back(x+val*(d-xc%d),1); // 正在形成的包与 d-xc%d 个当前物品组成一包
			cnt-=d-xc%d; // 用掉 d-xc%d 个物品
			r.emplace_back(val*d,(cnt)/d); // 每 d 个当前物品组成一包
			xc=cnt%d; // 余下的物品不满一包，组成正在形成的包
			x=xc*val; // 更新正在形成的包的价值
		}
	}
	return r;
}
inline int solve(int m2,int m3,int m6){ // 背包函数
	int z=m-m2*3-m3*2-m6;
	if(z<0)return 0;
	vector<pr>h,h2,h3,h6;
	for(int i=1;i<=n;i++){ // 按重量分类
		switch(v[i]){
			case 1:{
				h6.emplace_back(w[i],c[i]);
				break;
			}
			case 2:{
				h3.emplace_back(w[i],c[i]);
				break;
			}
			case 3:{
				h2.emplace_back(w[i],c[i]);
				break;
			}
		}
	}
	sort(h2.begin(),h2.end(),greater<pr>()); // 按价值降序排序
	sort(h3.begin(),h3.end(),greater<pr>());
	sort(h6.begin(),h6.end(),greater<pr>());
	int sum=choose(h2,m2)+choose(h3,m3)+choose(h6,m6); // 先选取不满一包的物品
	h2=hb(h2,2); // 再用余下物品绑包
	h3=hb(h3,3);
	h6=hb(h6,6);
	for(auto i:h2)h.push_back(i); // 把所有包混在一起
	for(auto i:h3)h.push_back(i);
	for(auto i:h6)h.push_back(i);
	sort(h.begin(),h.end(),greater<pr>()); // 降序排序
	return choose(h,z/6)+sum; // 在所有包中降序选取
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>v[i]>>w[i]>>c[i];
	for(int m2=0;m2<2;m2++){ // 枚举重量为 3（2 个一包），2（3 个一包）和 1（6 个一包）的余下个数。
		for(int m3=0;m3<3;m3++){
			for(int m6=0;m6<6;m6++)r=max(r,solve(m2,m3,m6));
		}
	}
	cout<<r;
	return 0;
}
```
:::

---

### 题解 11：题解：AT_abc442_g [ABC442G] Lightweight Knapsack

- 作者：limingyuan333（UID 889917）
- 发布时间：2026-01-25 19:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kmbwdp66

### 题意：
给定若干个物品，给定每个物品的权值，重量与个数，求 $c$ 容量下最多可以得到多少权值。
### 思路：
 - 单看题目发现是完全背包，但是背包容量非常大，不可能直接做，但是发现每个物品的重量也非常小只有 $3$，于是考虑对这个性质进行分析。
 - 首先我们知道如果我们可以知道每个重量选多少个物品那么我们完全可以直接贪心的从大往小选择。
 - 上面告诉我们，如果可以把三种权值变成一种，那么问题可以轻松解决。
 - 于是考虑把新的重量变成三者的最小公倍数，好处是每个物品都可以通过合并来使重量变成最小公倍数。例如：可以将 $6$ 个 $1$ 合并为 $1$ 个 $6$，其余类似。
 - 但是还存在问题就是，有一些部分是余下来不去合并的。例如：$7$ 个 $1$，将第 $1$ 个 $1$ 取出强制选择，剩余 $6$ 个进行合并，又或者将前 $4$ 个取出，其余不合并。于是考虑枚举每一组哪一些物品是余下来的，并且强制选择每组价值最大的前几个。之后把每组中的重量合并为最小公倍数。贪心选择前面几个即可，复杂度 $O(n \log n)$，代码如下。
```cpp
#include<bits/stdc++.h>
#define int long long
#define pii pair<int,int>
#define piv pair<int,vector<pii>>
#define mk make_pair
using namespace std;
int n,m;
vector<pii>ve[4];
pair<int,vector<pii>>Merge(vector<pii>v,int w,int lim){
    int bg=0;vector<pii>vec;int ed=0,W=0;int cnt=0;
    for(int j=0;j<v.size();j++){
        pii x=v[j];
        int s,num;tie(s,num)=x;
        if(num<=w){
            w-=num;cnt+=num*s;
            continue;
        }
        num-=w;cnt+=w*s;w=0;
        if(ed){
            if(num+ed<lim){
                ed+=num;W+=num*s;continue;
            }num-=(lim-ed);W+=(lim-ed)*s;
            vec.push_back(mk(W,1));
            ed=W=0;
        }
        int S=num/lim;
        if(S) vec.push_back(mk(lim*s,S));
        ed=num%lim;W=num%lim*s;
    }
    for(int j=1;j<vec.size();j++){
        assert(vec[j].first<=vec[j-1].first);
    }
    return mk(cnt,vec);
}
bool cmp(pii x,pii y){
    return x.first>y.first;
}
vector<pii>merge(vector<pii>v0,vector<pii>v1){
    vector<pii>v;int pos0=-1,pos1=-1;
    for(int i=1;i<=v0.size()+v1.size();i++){
        if(pos0+1<v0.size()&&pos1+1<v1.size()){
            if(v0[pos0+1].first>v1[pos1+1].first) ++pos0,v.push_back(v0[pos0]);
            else ++pos1,v.push_back(v1[pos1]);
        }
        else if(pos0+1==v0.size()) pos1++,v.push_back(v1[pos1]);
        else pos0++,v.push_back(v0[pos0]);
    }
     for(int j=1;j<v.size();j++) assert(v[j].first<=v[j-1].first);
    return v;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(NULL),cout.tie(NULL);
    cin>>n>>m;
    for(int i=1;i<=n;i++){
        int w,v,k;cin>>w>>v>>k;
        ve[w].push_back(mk(v,k));
    }int ans=0;
    for(int i=1;i<=3;i++) sort(ve[i].begin(),ve[i].end(),cmp);
    for(int x=0;x<6;x++){
        vector<pii>v0,v1,v2;int w0,w1,w2;
        tie(w0,v0)=Merge(ve[1],x,6);
        for(int y=0;y<3;y++){
            tie(w1,v1)=Merge(ve[2],y,3);
            for(int z=0;z<2;z++){
                tie(w2,v2)=Merge(ve[3],z,2);
                int w=m-x-y*2-z*3;int sum=w0+w1+w2;
                if(w<0) continue;
                w/=6;vector<pii> v=merge(v0,merge(v1,v2));
                for(int j=0;j<v.size();j++){
                    pii x=v[j];
                    if(x.second>=w){
                        sum+=w*x.first;break;
                    }
                    else sum+=x.second*x.first,w-=x.second;
                }ans=max(ans,sum);
            }
        }
    }cout<<ans<<'\n';
    return 0;
}
```
### 题外话：
```cpp
pos0<v0.size()-1&&pos1<v1.size()-1
```
你怎么知道我写了个这个调了一个多小时。

---

