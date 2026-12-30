# AT_abc461_f [ABC461F] Total Product is N

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc461_f

## 题目描述

给定一个正整数 $N$。

如果非空正整数序列 $A$ 满足下面所有条件，则称它是好的：

+ $A$ 中所有元素互不相同。
+ $A$ 中所有元素的总乘积为 $N$。

定义一个序列的得分为：该序列中所有数的和。

求出所有好序列的得分和。对 $998244353$ 取模。

## 输入格式

按以下格式从标准输入读入：

> $N$

## 输出格式

输出一行，为答案。

## 样例

### 样例输入 #1

```text
8
```

### 样例输出 #1

```text
80
```

### 样例输入 #2

```text
461
```

### 样例输出 #2

```text
1385
```

### 样例输入 #3

```text
100
```

### 样例输出 #3

```text
1702
```

## 提示

#### 样例 1 解释

有 $11$ 个好序列：$(1,2,4),(1,4,2),(1,8),(2,1,4),(2,4),(2,4,1),(4,1,2),(4,2),(4,2,1),(8),(8,1)$。
得分总和为 $7+7+9+7+6+7+7+6+7+8+9=80$。

#### 数据范围

+ $1 \le N \le 10^{10}$
+ 输入值为整数。

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-06-07 19:08
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/33ip4t1q

压哨翻盘这一块，毙完作弊 perf 起飞这一块。

---

![](https://cdn.luogu.com.cn/upload/image_hosting/j4ds5pcn.png)

查表可知因数数量不超过 $d=2304$。

考虑 dp，具体的，我们定义 $dp_{i,j,k}$ 表示决策到第 $i$ 个因子，已经选定了 $j$ 个因子，得到的乘积是 $k$ 的方案数。注意这里并不要求序列的顺序。

我们每次转移暴力枚举 $j$ 和 $k$ 就可以了，注意到 $k$ 也是 $n$ 的因子，所以时间复杂度是 $O(d^2\log n)$ 的。

注意我们需要维护的是和而不是方案数，但是在转移和的时候对于前面的每个方案当前数字转移过来都会产生贡献，所以是需要维护方案数的。

这两个都是很简单的 dp 就可以解决的，只要不写挂就可以了。

最后对于每个贡献，我们都需要乘上选择的数字数量的阶乘，这就是为什么设计状态的时候需要保留一个长度维的原因。

做完了。

```cpp
vector<int>ve;
int A[40];
int dp[2][40][2505];
int sm[2][40][2505];
map<int,int>mp;
inline void solve(){
    int n;
    cin>>n;
    ve.push_back(-1);
    int tp=0;
    for(int i=1;i*i<=n;i++)
    if(n%i==0){
        ve.push_back(i);
        mp[i]=++tp;
        if(i*i!=n)
        ve.push_back(n/i),
        mp[n/i]=++tp;
    }
    int m=ve.size()-1;
    dp[0][0][1]=1;
    for(int i=1;i<=m;i++){
        for(int j=0;j<=m;j++)
        for(int k=0;k<40;k++)
        dp[i&1][k][j]=dp[(i&1)^1][k][j],
        sm[i&1][k][j]=sm[(i&1)^1][k][j];
        for(int j=1;j<=m;j++){
            for(int k=1;k<40;k++)
            if((ve[i]<=sqrt(n)||ve[j]<=sqrt(n))&&n%(ve[i]*ve[j])==0)
            dp[i&1][k][mp[ve[i]*ve[j]]]+=dp[(i&1)^1][k-1][j],
            sm[i&1][k][mp[ve[i]*ve[j]]]+=(sm[(i&1)^1][k-1][j]+
                        ve[i]%mod*dp[(i&1)^1][k-1][j]%mod)%mod,
            sm[i&1][k][mp[ve[i]*ve[j]]]%=mod,
            dp[i&1][k][mp[ve[i]*ve[j]]]%=mod;
        }
    }
    int ret=0;
    for(int i=1;i<40;i++)
    ret=(ret+sm[m&1][i][mp[n]]*A[i]%mod)%mod;
    cout<<ret;
}
signed main(){
    A[0]=1;
    for(int i=1;i<40;i++)
    A[i]=A[i-1]*i%mod;
    int t=1;
    // t=read();
    while(t--)solve();
    return 0;
}
//「哎，我当然也不想跟你计较这些喔。」

// 护翼军第五师团，总团长室。
// 被甲族（Armado）一等武官抽着烟，吞云吐雾地说道：

//「不过你好歹身为武官，从铁丝网的洞钻出去买甜甜圈吃，感觉实在有病耶。」
// 有一项坏事露馅了。

//「既然要溜出去买东西，弄个军法严禁的酒才对嘛。那样的话，就算事情露馅了也比较光彩吧。」
// 不不不不不，这位大官，你在说什么啊？
```

---

### 题解 2：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：Taikoier_Ura（UID 1401095）
- 发布时间：2026-06-06 22:16
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/k0mr253d

## 说在前面

~~卡线过的。~~

还是挺简单的吧。

前置芝士：分解质因数、01 背包。

## 题目分析

先考虑一个东西，假设这个东西是一个大小为 $k$ 的无序集合，那么你把它转变为有序数列，就是 $k!$ 个有序数列。

所以总答案显然就是所有合法无序子集的元素和 $\times k!$ 之和。

观察：$N \le 10 ^ {10}$，有两个显然的性质：
- 约数总数少。
- 不同正整数相乘等于 $N$，最多只能选几十个。

这启示我们枚举所有约数并使用 01 背包 DP。

那么我们应该怎么设计这个东西呢？应该维护两个东西：

- $f _ {i,j}$：选 $i$ 个不同的数，乘积为 $j$ 的子集数量，注意这里的 $j$ 是作的映射，表示乘积为 $div _ j$，下面同理。
- $g _ {i,j}$：选 $i$ 个不同的数，乘积为 $j$ 的子集的元素和总和。

那么我们的转移，就是相当于做一个 01 背包一样，这里使用刷表法，$ni$ 表示下一步乘积做的映射，$d$ 表示新加入的数字：
$$
\begin{cases}
f _ {i+1, ni} \gets f _ {i+1, ni} + f _ {i, j} \\
g _ {i +1, ni} \gets g _ {i+1,ni} + g _ {i, j} + d \cdot f _ {i,j}
\end{cases}
$$

设 $N$ 的映射为 $p$，那么最终的答案就是这个式子：
$$
ans = \sum _ {i = 1} ^ {max\_i} g _ {i, p} \cdot i!
$$

## 完整代码

:::success[AC 代码]
```cpp
#include <bits/stdc++.h>

#define int long long

using namespace std;

namespace zcq_qwq {
    const int N = 50 + 5, mod = 998244353, M = 3000;

    int p[N], e[N], div[M], fact[N], f[N][M], g[N][M];

    int cd, cf;
    
    unordered_map<int, int> id;

    void BB(int n) { // 分解质因数
        cf = 0;
        for (int i = 2; i * i <= n; i++) {
            if (n % i == 0) {
                int cnt = 0;
                while(n % i == 0) {
                    cnt++;
                    n /= i;
                }
                p[cf] = i;
                e[cf] = cnt;
                cf++;
            }
        }
        if (n > 1) {
            p[cf] = n;
            e[cf] = 1;
            cf++;
        }
    }

    void BB2() { // 计算约数，存进 div
        cd = 1;
        div[0] = 1;
        for (int i = 0; i < cf; i++) {
            int sz = cd;
            int pe = 1;
            for (int j = 0; j < e[i]; j++) {
                pe *= p[i];
                for (int k = 0; k < sz; k++) {
                    div[cd++] = div[k] * pe;
                }
            }
        }
    }

    void main() {
        int x;
        cin >> x;
        BB(x);
        BB2();
        for (int i = 0; i < cd; i++) id[div[i]] = i; // 作映射
        fact[0] = 1; // 初始化
        for (int i = 1; i < N; i++) fact[i] = fact[i - 1] * i % mod;
        f[0][id[1]] = 1;
        for (int i = 0; i < cd; i++) { // 01 背包
            int d = div[i];
            int d_mod = d % mod;
            for (int k = N - 2; k >= 0; k--) {
                for (int j = 0; j < cd; j++) {
                    if (f[k][j] == 0) continue;
                    int m = div[j];
                    if (m > x / d) continue;
                    int nm = m * d;
                    if (id.find(nm) == id.end()) continue;
                    int ni = id[nm]; // 肥肠简单的转移
                    f[k + 1][ni] = (f[k + 1][ni] + f[k][j]) % mod;
                    int add = (g[k][j] + d_mod * f[k][j] % mod) % mod;
                    g[k + 1][ni] = (g[k + 1][ni] + add) % mod;
                }
            }
        }
        int ans = 0; 
        for (int k = 1; k < N; k++) { // 算答案
            ans = (ans + g[k][id[x]] * fact[k] % mod) % mod;
        }
        cout << ans << endl;
    }
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    zcq_qwq::main();
    return 0;
}
```
:::

## 说在后面

若代码、思路讲解有误，欢迎提出！

---

### 题解 3：AT_abc461_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-06-07 11:07
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/ppiy2ryv

做不了一点。

前面[这个工单](https://www.luogu.com.cn/ticket/HKRC696869)说这题是黄的（看我评论），我去，这对吗？？黄？？？吓哭了，你说 D 是黄我认，你说 E 是黄我认，你告诉我这个 F 是黄？

喵的。

---

首先肯定要分解因数啊，把 $n$ 的所有因数找出来存在 $d$ 数组里（设一共有 $m$ 个），排序后对其编号方便后续定义 DP 状态和转移 DP。时间复杂度 $O(\sqrt{n})$。

定义 $dp_{i,j}$ 表示当前分配的值的总乘积为 $i$（一定是 $n$ 的因数，用 $d$ 中编号记录）且总共分配了 $j$ 个值时的**和**，$g_{i,j}$ 表示同样状态下的总分配**方案数**。

初始化 $dp_{1,0} = 0$ 但 $g_{1,0} = 1$ 也就是什么都还没有的状态。类似背包，枚举新增因子 $i$、原先因子 $k$ 和原先数量 $j$，只要 $i \times k$ 还是 $n$ 的因数（如果不是了的话就不再可能累加到 $n$ 了）就可以转移，从 $dp_{k,j}$ 转移到 $dp_{ik,j+1}$（扩散型）。具体地，让 $dp_{ik,j+1} \gets dp_{ik,j+1} + ( dp_{k,j} + g_{k,j} i )$ 且 $g_{ik,j+1} \gets g_{ik,j+1} + g_{k,j}$ 即可。记得对 $998244353$ 取模。

最后的答案是多少呢？题目没有限制序列长度，所以是所有 $\sum dp_{n,x}$ 吗？当然不是！这里的 $dp$ 数组是按照**选取组合**来算的，而题目要求的是**排列**，所以答案是 $\sum (dp_{n,x} \times x!)$。

最终时间复杂度是 $O(\sqrt n + d(n)^2 B)$，其中 $d(n)$ 表示 $n$ 的因数个数，$B$ 表示序列的最长长度（取 $14$ 即可，因为 $14! > 10^{10} \ge n$）。

::::success[code && [submission](https://atcoder.jp/contests/abc461/submissions/76497603)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 2500;
const LL MOD = 998244353;
LL n,m,d[N];
LL dp[N][20],g[N][20];
LL Ans,fac[20];
map<LL,int> mp;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
inline void upd(LL &x,LL y){x=(x+y)%MOD;return;}
int main(){
    n=read(),m=0;
    for(LL x=1;x*x<=n;x++)
        if(n%x==0){
            d[++m]=x;
            if(n/x!=x)d[++m]=n/x;
        }
    sort(d+1,d+m+1);
    for(int i=1;i<=m;i++)mp[d[i]]=i;
    g[mp[1]][0]=1;
    for(int i=1;i<=m;i++)
        for(int j=13;j>=0;j--)
            for(int k=1;k<=m;k++){
                if(!dp[k][j]&&!g[k][j])continue;
                if(!mp.count(d[k]*d[i]))continue;
                int nxt=mp[d[k]*d[i]];
                upd(dp[nxt][j+1],dp[k][j]+g[k][j]*d[i]);
                upd(g[nxt][j+1],g[k][j]);
            }
    fac[0]=1;
    for(int x=1;x<=14;x++)fac[x]=fac[x-1]*x%MOD;
    for(int x=1;x<=14;x++)
        upd(Ans,dp[m][x]*fac[x]%MOD);
    cout<<Ans<<"\n";
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 4：我要水题解

- 作者：Daybreak_Firefly（UID 1053726）
- 发布时间：2026-06-07 11:04
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/sl3a0snr

首先通过观察得出数据范围内一个数最多只有 2304 个因数，优美序列的长度最多为 13。那大概就是需要 $O(d(n)^2 k)$ 的做法。

考虑 dp。

先默认该序列单调递增，最后对于不同长度的贡献再乘上 $k!$。

因为乘积肯定为 n 的因数，所以只需记录状态乘积为第几大的因数。再记录得到这个乘积使用了多少个数。再使用两个 dp 数组，一个解决方案数，一个解决序列和。

每次类似背包的从小到大把一个个因数加上去算贡献，实现如下式，dp 维护和，f 维护方案数，mp 是开个哈希表维护该因数的排名。

$$\begin{cases}
f[j][k] \leftarrow f[j][k] + f[p][k-1] \\[6pt]
dp[j][k] \leftarrow dp[j][k] + dp[p][k-1] + a[i] \cdot f[p][k-1]
\end{cases}
\quad \text{其中 } p = \operatorname{mp}\!\bigl(a[j] / a[i]\bigr),\ a[j] \bmod a[i] = 0$$

然后写代码即可。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int P=998244353;
int n,dp[3000][15],f[3000][15],a[3000],g[15],len,ans;
unordered_map < int , int > mp;
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	g[0]=1;
	for (int i=1;i<=13;i++) g[i]=g[i-1]*i%P;
	for (int i=1;i*i<=n;i++){
		if (n%i==0){
			a[++len]=i;
			if (i*i!=n) a[++len]=n/i;
		}
	}
	sort(a+1,a+len+1);
	for (int i=1;i<=len;i++) mp[a[i]]=i;
	f[1][0]=1;
	for (int i=1;i<=len;i++){
		for (int k=13;k;k--){
			for (int j=i;j<=len;j++){
				if (a[j]%a[i]!=0) continue;
				f[j][k]=(f[j][k]+f[mp[a[j]/a[i]]][k-1])%P;
				dp[j][k]=(dp[j][k]+dp[mp[a[j]/a[i]]][k-1]+a[i]*f[mp[a[j]/a[i]]][k-1]%P)%P;
			}			
}
	}
	for (int k=1;k<=13;k++) ans=(ans+g[k]*dp[len][k]%P)%P;
	cout<<ans;
	return 0;
} 
```

---

### 题解 5：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：zifeiwoye（UID 1387250）
- 发布时间：2026-06-07 23:08
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/thlvc92k

DP 好题。

### Problem

任意集合 $A$ 满足 $\prod_{i\in A} i=N$。求：

$$
|A|!\sum_{i\in A} i
$$

### Analize

我们发现这个可以枚举每一个因子的进行搜索。简单的估计一下，因子个数不超过 5000 个，$|A|$ 小于 50。

注意到消去一个因子后还是这个数的其中一个因子，所以这个搜索是有范围的，接下来发现我们剩下所需要的和就是搜索的范围，我们就可以考虑 DP。同时在设计状态时还要增加一维作为前面选择的个数（因为还有计数的可能性）。

我们就可以这样写出来一个记忆化搜索，空间很明显的 MLE 了。

考虑优化，发现这样子记忆化搜索的本质是是一个背包，可以把前面选择的个数这一维压掉。

### Solution

记 $val_i$ 为排名为 $i$ 的因子

$f_{j,k}$ 为选择了一些乘积是 $j$，且恰好选了 $k$ 个因子的方案数。

$g_{j,k}$ 为元素和之和。

则有：

$$
f_{t,k}=\sum_{i\cdot j=t,val_{i}\cdot val_{j}=val_{t}}f_{j,k-1}\\
g_{t,k}=\sum_{i\cdot j=t,val_{i}\cdot val_{j}=val_{t}}g_{j,k-1}\cdot val_i
$$

采用因子递增的方式递推。

发现这个算法劣在了找 $val_{i}\cdot val_{j}=val_{t}$ 上预处理一下即可。

### Code

```cpp
#include<bits/stdc++.h>
using namespace std;

#ifdef ONLINE_JUDGE
#define inline __attribute__((always_inline))
#define debug(x)
#else
#define debug(x) cerr<<#x<<" = "<<x<<"\n";
#endif
#define int long long

const int MOD=998244353,MAXN=5005,MAXK=50;
int n,cnt,val[MAXN],fact[MAXK],nxt[MAXN][MAXN],dpn[MAXN][MAXK],dps[MAXN][MAXK],tmpn[MAXN][MAXK],tmps[MAXN][MAXK];

signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i*i<=n;i++)
	{
		if(n%i==0)
		{
			val[++cnt]=i;
			if(i*i!=n)
			{
				val[++cnt]=n/i;
			}
		}
	}
	sort(val+1,val+cnt+1);
	for(int i=1;i<=cnt;i++)
	{
		for(int j=1;j<=cnt;j++)
		{
			nxt[i][j]=-1;
			if(n/val[i]<val[j])
			{
				continue;
			}
			int pp=val[i]*val[j];
			if(n%pp!=0)
			{
				continue;
			}
			int pos=lower_bound(val+1,val+cnt+1,pp)-val;
			if(pos<=cnt&&val[pos]==pp)
			{
				nxt[i][j]=pos;
			}
		}
	}
	dpn[1][0]=1;
	dps[1][0]=0;
	for(int i=2;i<=cnt;i++)
	{
		int modv=val[i]%MOD;
		for(int j=1;j<=cnt;j++)
		{
			for(int k=0;k<MAXK-1;k++)
			{
				tmpn[j][k]=0;
				tmps[j][k]=0;
			}
		}
		for(int j=1;j<=cnt;j++)
		{
			int to=nxt[i][j];
			if(to==-1)
			{
				continue;
			}
			for(int k=0;k<MAXK-1;k++)
			{
				if(dpn[j][k]==0)
				{
					continue;
				}
				tmpn[to][k+1]=(tmpn[to][k+1]+dpn[j][k])%MOD;
				int add=(dps[j][k]+dpn[j][k]*modv)%MOD;
				tmps[to][k+1]=(tmps[to][k+1]+add)%MOD;
			}
		}
		for(int j=1;j<=cnt;j++)
		{
			for(int k=1;k<MAXK;k++)
			{
				dpn[j][k]=(dpn[j][k]+tmpn[j][k])%MOD;
				dps[j][k]=(dps[j][k]+tmps[j][k])%MOD;
			}
		}
	}
	for(int k=MAXK-2;k>=1;k--)
	{
		dpn[cnt][k]=(dpn[cnt][k]+dpn[cnt][k-1])%MOD;
		dps[cnt][k]=(dps[cnt][k]+dps[cnt][k-1]+dpn[cnt][k-1])%MOD;
	}
	fact[0]=1;
	for(int i=1;i<MAXK;i++)
	{
		fact[i]=(fact[i-1]*i)%MOD;
	}
	int ans=0;
	for(int k=1;k<MAXK;k++)
	{
		int cur=dps[cnt][k];
		int sum=(cur*fact[k])%MOD;
		ans=(ans+sum)%MOD;
	}
	cout<<ans;
	return 0;
}
```````

---

### 题解 6：AT_abc461_f [ABC461F] Total Product is N

- 作者：AstaVenti_（UID 764773）
- 发布时间：2026-09-04 17:23
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/bhfja0jo

这是一篇不用 DP 的题解。

对于给定的数 $N$，枚举拆分出来的长度 $l$（先不考虑序列中有 $1$  的情况）。

例如对于 $N=100$：
- $l=1$ 时 $A_1=(100)$；
- $l=2$ 时，尝试将 $100$ 拆分成两个数 $x$ 和 $y$，满足 $x<y$，满足条件的 $A_2$ 有 $(2,50),(4,25),(5,20)$。
- $l=3$ 时，尝试将 $l=2$ 中序列中的一个数拆分，满足整个序列单调递增，经尝试只有 $A_3=(2,5,10)$ 满足条件。
- $l=4$ 时，由于在 $l=3$ 时的序列的最后一个数 $10$ 已经不能继续拆分，结束。

最终答案为 $l$ 长度下拆分出的所有集合的总和乘上 $l$ 的全排列，再加上考虑 $1$ 时的答案，形式化地，答案为：

$$\sum_{l=1}^{\max l}\sum_{S\in A_l}\left(l!\times \sum S_i+(l+1)!\times \left(\left(\sum S_i\right)+1\right)\right)$$

令 $\sum S_i=s$，则原式化为：

$$\sum_{l=1}^{\max l}\sum_{S\in A_l}\left(s\times l!+(s+1)\times (l+1)!\right)$$

$$=\sum_{l=1}^{\max l}\sum_{S\in A_l}((l+2)\times l!\times s+(l+1)!)$$

$$=\sum_{l=1}^{\max l}\sum_{S\in A_l}\left[\frac{(l+2)!}{l+1}\times s+(l+1)!\right]$$

注意到这个式子只和 $l,s$ 有关，因此我们只需要关注 $l$ 相同时有多少个序列，这些序列之和为多少。设序列个数为 $k_l$，和为 $m_l$。

原式化为：

$$\sum_{l=1}^{\max l}\left[\frac{(l+2)!}{l+1}\times m_l+(l+1)!\times k_l\right]$$

注意到每一个 $S$ 本身其实并不重要，因此我们可以将上面的枚举过程简化为一个三元组 $(\min,x,s)$，表示目前如果要拆分最后一个数 $x$，其最小的因数要大于 $\min$，此刻集合中**除去最后一个数** $x$ 的总和为 $s$。

再次以 $N=100$ 为例：

- $l=1$ 时 $A_1=\{(0,100,0)\}$，$\text{ans}_1=\frac{3!}{2}\times 100+2!=302$；
- $l=2$ 时 $A_2=\{(2,50,2),(4,25,4),(5,20,5)\}$，$\text{ans}_2=\frac{4!}{3}\times (52+29+25)+3\times 3!=8\times 106+18=866$；
- $l=3$ 时 $A_3=\{(5,10,7)\}$，$\text{ans}_3=\frac{5!}{4}\times 17+4!=534$。

$\text{ans}=302+866+534=1702$。

---

现在考虑从一个 $(\min,x,s)$ 能推出哪些状态。

假设推出了一个形如 $(\min',y,t)$ 的状态，则需要满足的条件为 

$$\begin{cases}\text{min}'>\min\\
\text{min}'\times y=x\\
\text{min}'+s=t\end{cases}$$

因此我们只需要枚举 $\min'$ 即可求出 $y=\frac{x}{\min'},t=s+\min'$。

当然如果 $\min>\sqrt x$ 直接返回就可以了。

注意 $N=1$ 的情况要特判掉。

```cpp
#include<bits/stdc++.h>
#include<atcoder/all>
using namespace std;
using namespace atcoder;
typedef long long ll;
typedef modint998244353 mint;
ll n,lmax,k[22],m[22];
mint ans=0,jc[22];
void dfs(ll l,ll mn,ll x,ll s){
	lmax=max(l,lmax),k[l]++,m[l]+=x+s;
	for(ll mnp=mn+1;mnp*mnp<x;mnp++)
		if(x%mnp==0)dfs(l+1,mnp,x/mnp,s+mnp);
}
int main(){
	cin>>n;
	if(n==1)return cout<<1,0;
	jc[0]=1;for(ll i=1;i<=20;i++)jc[i]=jc[i-1]*i;
	dfs(1,1,n,0);
	for(ll l=1;l<=lmax;l++)
		ans+=(jc[l+2]/(l+1)*m[l]+jc[l+1]*k[l]);
	cout<<ans.val();
}
```

---

### 题解 7：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：FygenCughen2（UID 1805215）
- 发布时间：2026-06-08 15:00
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ehx46zzb

**发现 $n$ 因数个数最多有 $2000$ 个左右。**

考虑 dp。

初始想法：令 $dp_{i,j}$ 表示前 $i$ 个因子乘积为 $j$ 的和。

乘积太大但发现必须是 $n$ 的因子，

可以把状态变成 $dp_{i,j}$ 表示前 $i$ 个因子乘积为第 $j$ 个因子的和。

没法转移，考虑再添一维。

发现一个集合对应很多个序列，
而转移类似在之前的原序列上插入，有原序列的长度 $+1$ 个位置可以插入，则还要记当前的序列长度。

状态就变成了 $dp_{i,j,k}$ 表示前 $i$ 个因子乘积为第 $j$ 个因子，选了 $k$ 个数的和。

**发现选的数字个数不会超过 $14$。**

可以发现还要用 $f_{i,j,k}$ 记录对应的方案数。

$f$ 的转移：$f_{i,j,k}=f_{i-1,j,k}+f_{i-1,pos_{(\frac{j}{a_i})},k-1}\times k$

$dp$ 的转移：$dp_{i,j,k}=dp_{i-1,j,k}+dp_{i-1,pos_{(\frac{j}{a_i})},k-1}\times k+f_{i-1,pos_{(\frac{j}{a_i})},k-1}\times k\times a_i$

（其中 $a_i$ 表示第 $i$ 个因子，$pos{(i)}$ 表示值对应在的因子下标）

（需要满足 $j$ 是 $a_i$ 的倍数才有第二种转移）

代码中最初 MLE 了，开了滚动数组。

还有不看第一维（滚动数组那一维）的情况下，

代码中的 $dp_1$ 对应原文的 $dp$，$dp_0$ 对应原文中的 $f$。

注意初始化部分。

代码：
```
#include<bits/stdc++.h>
using namespace std;
typedef long long i64;

const int mod=998244353;
i64 n;
i64 a[2305];
int m=0;
int pos[2305][2305];
i64 dp[2][2][2305][15];
//注意选的因数个数会很少！

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n;
	for(i64 i=1;i*i<=n;i++) {
		if(n%i==0) {
			i64 j=n/i;
			if(i!=j) {
				a[++m]=i;
				a[++m]=j;
			}
			else {
				a[++m]=i;
			}
		}
	}
	sort(a+1, a+m+1);
	for(int i=1;i<=m;i++) {
		for(int j=1;j<=m;j++) {
			pos[i][j]=lower_bound(a+1, a+m+1, a[i]/a[j])-a;
		}
	}
	dp[0][0][1][0]=1;
	dp[0][1][1][0]=0;
	for(int i=1;i<=m;i++) {
		dp[1][0][1][0]=1;
		dp[1][1][1][0]=0;
		for(int j=1;j<=m;j++) {
			for(int k=1;k<=min(i, 14);k++) {
				dp[1][0][j][k]=dp[0][0][j][k];
				dp[1][1][j][k]=dp[0][1][j][k];
				if((a[j]%a[i])!=0) {
					continue;
				}
				int x=pos[j][i];
				dp[1][0][j][k]+=dp[0][0][x][k-1]*k%mod;
				dp[1][0][j][k]%=mod;
				dp[1][1][j][k]+=dp[0][1][x][k-1]*k%mod;
				dp[1][1][j][k]+=dp[0][0][x][k-1]*k%mod*(a[i]%mod)%mod;
				dp[1][1][j][k]%=mod;
			}
		}
		memcpy(dp[0], dp[1], sizeof(dp[0]));
		memset(dp[1], 0, sizeof(dp[1]));
	}
	i64 ans=0;
	for(int i=1;i<=min(m, 14);i++) {
		ans+=dp[0][1][m][i];
		ans%=mod;
	}
	cout << ans << '\n';
	return 0;
}
```

---

### 题解 8：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：Re_FYCCCCTA（UID 923403）
- 发布时间：2026-06-07 15:38
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/jt6ctqby

### [AT_abc461_f Total Product is N](https://www.luogu.com.cn/problem/AT_abc461_f)

考场上怎么全想暴搜了……

![](https://cdn.luogu.com.cn/upload/image_hosting/w3fwpfq3.png)

神图。

---

设 $\{d_i\}$ 为 $n$ 的因数集合，其大小为 $m$。考虑 dp，设 $f_{i,j,k},g_{i,j,k}$ 分别表示考虑前 $i$ 个因数，选了 $j$ 个，因数乘积为 $k$ 时的方案数 / 分数，这里不考虑顺序。则答案为 $\sum_i g_{m,i,n}\times i!$。

转移时，枚举三维，考虑 $d_i$ 是不是 $k$ 的因数：

- 如果 $d_i \mid k$，则考虑选不选 $d_i$：

  - $f_{i,j,k}=f_{i-1,j,k}+f_{i-1,j-1,\frac{k}{d_i}}$
  - $g_{i,j,k}=g_{i-1,j,k}+(g_{i-1,j-1,\frac{k}{d_i}}+f_{i-1,j-1,\frac{k}{d_i}}\times d_i)$

- 如果 $d_i \nmid k$，则两者都只能从 $(i-1,j,k)$ 的状态转移过来。

接下来我们来分析时间复杂度：

- 即使尽可能小地选择因数，即依次选 $1,2,3,\dots$，到 $14$ 时就有 $14!>10^{10}$，于是第二维只用枚举到 $14$。
- $k$ 也一定是 $n$ 的因数，只用枚举 $m$ 次。

于是总时间复杂度为 $O(14m^2)$，看表，$m\le 2304$，可以通过！

---

这种和因数有关的题目感觉能有因数个数不多的直觉很重要啊！

---

### [代码](http://atcoder.jp/contests/abc461/submissions/76501900)

---

### 题解 9：想不出 CCB 标题了

- 作者：clx201022（UID 552688）
- 发布时间：2026-06-07 22:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d2vtkpwa

## 分析

容易发现[本题](https://atcoder.jp/contests/abc461/tasks/abc461_f)对于任意一个 $N$ 总是可以拆成若干个 $j\times k = N$ 从而分成若干个更小的问题，考虑 DP。

假设目前序列 $A$ 长 $len$ 总乘积为 $j$，塞一个 $k$ 进去变成长度 $len+1$ 总乘积 $j\times k$。因为每个数都不一样所以放在哪里都算作是一种独立的方案。这一步的方案数有 $len+1$ 种。

但如果直接对每个数设计状态时间和空间都不够。发现途中用到的只有 $N$ 的约数。提前 $\mathcal{O}(\sqrt{N})$ 预处理约数是可以接受的。类似离散化，不存储约数本身而是存储约数的编号。

设 $f_{i,len,j}$ 为考虑到第 $i$ 个约数长度为 $len$，总乘积为 $j$ 的序列 $A$ 方案数，$g_{i,len,j}$ 为第 $i$ 个约数长度为 $len$，总乘积为 $j$ 的序列 $A$ 所有方案的元素总和，即子问题的答案。

类似 [P3861 拆分](https://www.luogu.com.cn/problem/P3861) 01 背包状物，本题的状态转移也很像背包（并且也可以滚动数组优化）。

设第 $i$ 个因数为 $facnum_i$。

一般地，有转移：

$$
f_{i,len,j}\gets f_{i-1,len,j}\\
g_{i,len,j}\gets g_{i-1,len,j}
$$

在 $facnum_i\times facnum_j=facnum_k$ 时有转移：

$$
f_{i,len,k}\gets f_{i-1,len-1,j}\times len\\
g_{i,len,k}\gets f_{i-1,len-1,j}\times len \times facnum_i + g_{i-1,len-1,j}\times len
$$

最后 $g_{d(n),len,d(n)}$ 加和统计答案即可。

长度部分可以注意到 $13!<10^{10}<14!$，所以 $A$ 最长也就 $13$。乘上约数数量 $\mathcal{O}(\sqrt{N})$，常数不大，可以接受。

## 实现

取模和边界情况的细节这里不多赘述，读者可以自行阅读代码。

对约数进行排序不是必须的，但是会让很多地方的编码方便许多，特别是滚动数组优化的部分。

:::success[[AC](https://atcoder.jp/contests/abc461/submissions/76532755)]

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
constexpr ll mod = 998244353, mxd = 3003, Asiz = 14;
ll n;
int d = 0;
ll facnum[mxd];
int id[1000001]; // 因数的 id
stack<ll> s;
ll f[Asiz][mxd], g[Asiz][mxd];
ll ret = 0;
int main()
{
	cin >> n;
	ll sqrtn = sqrt(n);
	for (ll i = 1; i * i <= n; i++)
	{
		if (n % i == 0)
		{
			facnum[++d] = i;
			if (i * i != n) s.push(n / i);
		}
	}
    for (;!s.empty(); s.pop()) facnum[++d] = s.top();
	// n 的所有因数
	memset(id, 0, sizeof id);
	for (int i = 1; i <= d; i++) if (facnum[i] <= sqrtn) id[facnum[i]] = i; // O(d(n))
    // 因为排序了所以实际上可以写在 for 里面，但是不卡常所以无所谓了
	// for (int i = 1; i <= d; i++) cout << facnum[i] << ' ' << id[facnum[i]] << " \n"[i == d];
	auto getid = [&](ll x) -> int
	{
		// cout << x << ' ' << (x <= sqrtn ? id[x] : d - id[n / x] + 1) << endl;
		return x <= sqrtn ? id[x] : d - id[n / x] + 1;
	}; // O(1)
	f[0][1] = 1; // 考虑前 i 个约数（滚掉了） 选 j 个 乘积为第 k 个约数的方案数
	for (int i = 1; i <= d; i++)
	{
		ll rst = n / facnum[i];
		int rstid = getid(rst);
		for (int len = Asiz - 1; len >= 1; len--) // 最大个数
		{
			for (int j = rstid; j >= 1; j--)
			{
				if (rst % facnum[j]) continue;
				int k = getid(facnum[i] * facnum[j]);
				(f[len][k] += f[len - 1][j] * len % mod) %= mod; // 每个位置都可以插 互不相同所以插哪里都不一样
				(g[len][k] += f[len - 1][j] * len % mod * (facnum[i] % mod) % mod + g[len - 1][j] * len % mod) %= mod;
				// 方案中新加的第 i 个约数的贡献和原本的数新增加的方案的贡献
			}
		}
	}
	for (int len = 0; len < Asiz; len++)
	{
		ret += g[len][d]; // 每种长度凑到 n
		if (ret >= mod) ret -= mod;
	}
	cout << ret;
	return 0;
}

```

:::

参考了 @[JunjieCharles](luogu://user/12385) 的《[题解：P3861 拆分](https://www.luogu.com.cn/article/slutbttd)》。

## 创作声明

本文遵循 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans) 协议。

保证本文未使用 GenAI 工具辅助创作。

转载例如下：

> ```py
> [原文](https://www.luogu.com.cn/article/d2vtkpwa)作者为 [clx201022](https://www.luogu.com.cn/user/552688)，转载人保证会遵循 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans) 协议：以适当的方式署名，不以盈利为目的进行转载，并以相同方式共享。
> ```

---

### 题解 10：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：rhn7（UID 760998）
- 发布时间：2026-06-07 22:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tpshzami

暴力可过，给到拉完了，建议把 $n$ 开到 $10^{12}$。

注意到 $\max d(n)=2304$，将所有 $n$ 的因数排序，然后有这样一个 DP，$f_{i,j,k}$ 表示只考虑前 $i$ 个因数，乘积为第 $j$ 个因数，用了 $k$ 个数的方案数，$g_{i,j,k}$ 表示所有方案和的总和，转移是简单的：

$f_{i,j,k}=f_{i-1,j,k}+f_{i-1,p_{\frac{a_j}{a_i}},k-1}[a_i\mid a_j]$。

$g_{i,j,k}=g_{i-1,j,k}+(g_{i-1,p_{\frac{a_j}{a_i}},k-1}+a_i×f_{i-1,p_{\frac{a_j}{a_i}},k-1})[a_i\mid a_j]$。

其中 $a_i$ 表示第 $i$ 个因数，$p_x$ 表示 $x$ 是第几个因数。$x^2 \le n$ 时 $p_x$ 可以直接存，$x^2>n$ 时 $p_x=d(n)-p_{\frac{n}{x}}+1$。

最后答案是 $\sum g_{d(n),d(n),k} × k!$。这里 $k$ 不超过 $14$ （$15!>10^{12}$），所以可以轻松通过。

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=1e6+5,P=998244353;
ll n,m,ans,g[2][2320][15],f[2][2320][15],a[N],fac[15],p[N];
ll get(ll x){
    if(x<=n/x) return p[x];
    return m-p[n/x]+1;
}
int main(){
    ios::sync_with_stdio(0);
    cin>>n;fac[0]=1;
    for(ll i=1;i<15;i++) fac[i]=fac[i-1]*i%P;
    for(ll i=1;i*i<=n;i++){
        if(n%i==0){
            a[++m]=i;
            if(i!=n/i) a[++m]=n/i;
        }
    }
    sort(a+1,a+m+1);
    for(ll i=1;i<=m;i++){
        if(a[i]<=n/a[i]) p[a[i]]=i;
    }
    f[0][1][0]=1;
    for(ll i=1;i<=m;i++){
        ll p=(i&1);
        for(ll j=1;j<=m;j++){
            for(ll k=0;k<15;k++){
                (f[p][j][k]+=f[!p][j][k])%=P;(g[p][j][k]+=g[!p][j][k])%=P;
                if(a[j]%a[i]==0&&k){
                    ll x=get(a[j]/a[i]);
                    (f[p][j][k]+=f[!p][x][k-1])%=P;
                    (g[p][j][k]+=g[!p][x][k-1]+f[!p][x][k-1]*a[i])%=P;
                }
            }
        }
        memset(f[!p],0,sizeof(f[!p]));memset(g[!p],0,sizeof(g[!p]));
    }
    for(ll i=1;i<15;i++) (ans+=g[m&1][m][i]*fac[i])%=P;
    cout<<ans;
    return 0;
}
```

---

### 题解 11：ABC461F

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-06-06 22:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g1towtcs

竟然没做出来。

设 $f_{i,j,k}$ 为从小到大选了 $k$ 个数，乘积为 $i$，最后一个选了 $j$ 的分数和。注意只需要存储 $i,j$ 均为 $n$ 的因数的情形。

同时设 $g_{i,j,k}$ 为为从小到大选了 $k$ 个数，乘积为 $i$，最后一个选了 $j$ 的方案数以辅助转移。

一次转移枚举 $x$ 使得 $(x \cdot i) \mid n$ 且 $x > j$，进行以下转移：

+ $f_{x \cdot i,x,k+1} \gets f_{i,j,k}+g_{i,j,k} \cdot x$；
+ $g_{x \cdot i,x,k+1} \gets g_{i,j,k}$。

答案为 $\sum f_{n,x,k} \cdot k!$。

能过吗？时间复杂度分析一下是 $O(d(n)^3m)$ 的，其中 $m$ 是最小的满足 $m! \ge n$ 的数。大概是 $2 \times 10^{11}$。显然过不去。

但是发现严重跑不满，且可以忽略掉 $g_{i,j,k}=0$ 的 $(i,j,k)$ 转移。这样就过了。（好玄学）

```cpp
#include<bits/stdc++.h>
#define N 2600
#define ll long long
#define p 998244353
using namespace std;
int c,dp[N][N],f[N][N],ndp[N][N],nf[N][N],frac[N],ans;
ll n,d[N]; unordered_map<ll,int> mp;
int main(){
	cin>>n;
	if(n==1){cout<<1<<endl;return 0;}
	for(ll x=1;x*x<=n;x++) if(n%x==0){
		d[++c]=x;
		if(x*x<n) d[++c]=n/x;
	}
	sort(d+1,d+c+1);
	for(int i=0;i<=16;i++) frac[i]=i?1ll*frac[i-1]*i%p:1;
	for(int i=1;i<=c;i++) mp[d[i]]=i;
	for(int k=0;k<=16;k++){
		if(k==0) f[1][1]++;
		if(k==1) dp[1][1]++,f[1][1]++;
		for(int i=1;i<=c;i++) for(int j=1;j<=i;j++) if(dp[i][j]||f[i][j])
			for(int l=j+1;l<=c;l++){
				int z=mp[d[i]*d[l]];
				if(d[i]*d[l]>n) break;
				if(!z) continue;
				ndp[z][l]=((ndp[z][l]+dp[i][j])%p+1ll*f[i][j]*(d[l]%p)%p)%p;
				nf[z][l]=(nf[z][l]+f[i][j])%p;
			}
		for(int j=1;j<=c;j++) if(dp[c][j]) ans=(ans+1ll*dp[c][j]*frac[k]%p)%p;
		for(int i=1;i<=c;i++) for(int j=1;j<=i;j++) dp[i][j]=ndp[i][j],f[i][j]=nf[i][j],ndp[i][j]=nf[i][j]=0;
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 12：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：chrispang（UID 786127）
- 发布时间：2026-06-07 23:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/il2l587d

由于任意一个满足要求的序列都可以看作是由 
$n$ 的几个不同因子组成，假设我们找到了一组大于 $1$ 的因子集合 $S = \{a_1,a_2,\dots,a_m\}$ 使得 $\prod a_i = n$，该集合的大小为 $m$，元素和为 $s$。

贡献分数为 $m!\times s$。

这样就计算出一组集合的贡献了。

由于 $n \le 10^{10}$，因此 $n$ 的约数数量与 $n$ 的互异因子很少。

这就表明 01 背包是一个不错的选择。

- **定义**：
  > 定义 $f_{i,j}$ 表示从 $n$ 的约数中选择 $i$ 个数使得乘积为 $j$ 的子集数量。
  > 
  > 定义 $g_{i,j}$ 表示从 $n$ 的约数中选择 $i$ 个数使得乘积为 $j$ 的子集元素总和。
  >
  > 注意上述状态的第二维其实是一种映射，因为 $j$ 的种类不多，但元素很大。
- **状态转移方程**：
  > 这里我们假设 $v$ 为新来的元素，可得
  >
  > $$
  > f_{i+1,v\times k}\gets f_{i+1,v\times k}+f_{i,v}\\
  > g_{i+1,v\times k}\gets g_{i+1,v\times k}+g_{i,j}+v\times f_{i,j}
  > $$
- **初始化**：$f_{0,0}=1,g_{0,0}=0$。

设 $n$ 的约数集合为 $T$，那么答案为：

$$
ans = \sum _ {i = 1} ^ {} g_{i,T} \times i!
$$

AC 记录：https://atcoder.jp/contests/abc461/submissions/76524878

---

### 题解 13：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：banglee（UID 681292）
- 发布时间：2026-06-08 12:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sormkner

## 思路

注意到题目问“所有好序列的分数之和”，所以考虑把有序的问题转成无序的来做。

对一个大小为 $k$、元素之和为 $sum$ 的合法子集，它能生成 $k!$ 个有序序列，每个序列分数都是 $sum$，贡献是 $k! \cdot sum$。但 $1$ 比较特殊，加不加进去都不影响乘积，所以把它单独处理。

设 $S$ 是一个不含 $1$ 的、乘积为 $N$ 的 $k$ 元子集，元素和为 $sum$，它产生了两种序列：

- 不含 $1$ 的序列。$k!$ 个序列，每个分数是 $sum$，贡献 $k! \cdot sum$。
- 含 $1$ 的序列。$(k+1)!$ 个序列，每个分数 $sum+1$，贡献 $(k+1)! \cdot (sum+1)$。

合并一下就是 $k!(k+2) sum + (k+1)!$，所以只需对不含 $1$ 的合法子集统计方案数和元素和之和就行了。

设 $N$ 的因子排好序为 $d_1 < d_2 < \cdots < d_m$，我们定义 $dp1[i][j]$ 表示不含 $1$ 的且乘积恰为 $d_i$ 的 $j$ 元子集方案数，$dp2[i][j]$ 表示同条件下，所有方案中元素之和的总和。

枚举“当前加入的新元素”$d_i$（$i \ge 2$），找所有前驱状态 $d_p$，转移到 $d_{idx}=d_p \cdot d_i$，状态转移方程为：

$$
\begin{cases}
dp1[idx][j] \gets dp1[idx][j] + dp1[p][j-1] \\
dp2[idx][j] \gets dp2[idx][j] + dp2[p][j-1] + dp1[p][j-1] \cdot d_i
\end{cases}
$$

第二行后一项是把 $d_i$ 加入每个旧方案带来的新贡献。

最终对每个大小 $j$，把 $dp1[m][j]$ 和 $dp2[m][j]$ 代入公式累加即可。

## Code

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
int n,m,d[8005],f[15],dp1[8005][15],dp2[8005][15];
signed main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n;
	for (int i=1;i*i<=n;i++)
		if (n%i==0) {
			d[++m]=i;
			if (i*i!=n) d[++m]=n/i;
		}
	sort(d+1,d+1+m);
	dp1[1][0]=1;
	for (int i=2;i<=m;i++)
		for (int p=upper_bound(d+1,d+1+m,n/d[i])-d-1;p>=1;p--)
			if (n%(d[i]*d[p])==0) {
				int idx=lower_bound(d+1,d+1+m,d[i]*d[p])-d;
				for (int j=1;j<=12;j++) {
					if (dp1[p][j-1]==0) continue;
					dp1[idx][j]=(dp1[idx][j]+dp1[p][j-1])%mod;
					dp2[idx][j]=(dp2[idx][j]+dp2[p][j-1]+dp1[p][j-1]*(d[i]%mod))%mod;
				}
			}
	f[0]=1;
	for (int i=1;i<=14;i++)
		f[i]=f[i-1]*i%mod;
	int ans=0;
	for (int j=0;j<=12;j++) {
		if (dp1[m][j]==0) continue;
		int t1=f[j]*(j+2)%mod*dp2[m][j]%mod;
		int t2=f[j+1]*dp1[m][j]%mod;
		ans=(ans+t1+t2)%mod;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 14：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-06-07 18:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/22dmh53o

## 题意简述
给定 $n$，求满足下列条件的所有序列 $\{p_k\}$ 的元素和的和：
1. $\forall 1 \le i < j \le k$ 均有 $p_i \ne p_j$。
2. $\prod_{i=1}^k p_i = n$。

## 思路
第一个条件不好刻画，我们对序列 $\{p_k\}$ 增加一个“单调递增”的条件。这个单调递增的序列重新排列后可以生成 $k!$ 个合法新序列，每一个生成的序列的元素和都一样。故加上限定条件后对于长度为 $k$ 的序列计算答案时只需乘以 $k!$。

然后考虑 DP。设 $c_{i,j,l}$ 和 $dp_{i,j,l}$ 分别表示乘积为 $i$，最后一个元素为 $j$，长度为 $l$ 的合法序列的数量和元素和总和。

边界条件是只有一个元素 $i$，$c_{i,i,1} = 1$，$dp_{i,i,1} = i$。所求答案即 $\sum k! \sum_{i \mid n} dp_{n,i,k}$。

转移至状态 $c_{i,j,l}$ 时，由于最后一个元素是 $j$，则前 $l-1$ 个元素的积是 $\frac{i}{j}$，且第 $l-1$ 个元素需要小于 $j$。故有方程：

$$c_{i,j,l} = \sum_{k < j} c_{\frac{i}{j},k,l-1}$$

而 $dp_{i,j,l}$ 则是在上面的基础上，给每一个序列加上一个 $j$，故有：

$$dp_{i,j,l} = c_{i,j,l} \times j + \sum_{k < j} dp_{\frac{i}{j},k,l-1}$$

若直接这样做时间复杂度明显超标，但由于第二个条件我们有 $i,j \mid n$，所以 $i,j$ 的取值只有 $n$ 的因数个数 $d(n)$ 种。时间复杂度 $O(d(n)^3 \log d(n) \max l)$，对数来源于原值变成离散值的二分。

我们注意到转移只依赖于第 $l-1$ 个元素 $k < j$ 的情况，考虑使用前缀和优化。每处理完一对 $(i,l)$ 就求出 $c'_{i,j,l} = \sum_{k \le j} c_{i,k,l}$ 和 $dp'_{i,j,l} = \sum_{k \le j} dp_{i,k,l}$ 的值，转移时直接从 $c'_{\frac{i}{j},j-1,l-1}$ 和 $dp'_{\frac{i}{j},j-1,l-1}$ 取值。时间复杂度达到了 $O(d(n)^2 \log d(n) \max l)$。

但是这样会爆空间，使用滚动数组把 $l$ 一维滚动掉，空间复杂度优化至 $O(d(n)^2)$。

由于每个元素都不相等，而 $14! > 10^{10}$，故 $\max l \le 13$。在 $1 \sim 10^{10}$ 中因数个数最大的数有 $2304$ 个因数，故该算法足以通过本题。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr ll MOD = 998244353;
ll n;
ll c[2][2311][2311];
ll dp[2][2311][2311];
ll val[2311]; // 离散值 -> 原值
int m = 0;
ll fac[14];
void init() {
  for (int i = 1; i * i <= n; i++) {
    if (n % i)
      continue;
    val[++m] = i;
    if (i * i != n)
      val[++m] = n / i;
  }
  sort(val + 1, val + m + 1);
  fac[0] = 1;
  for (int i = 1; i <= 13; i++)
    fac[i] = fac[i - 1] * i % MOD;
}
inline int f(ll x) { return lower_bound(val + 1, val + m + 1, x) - val; } // 原值 -> 离散值
ll ans = 0;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n;
  init();
  for (int i = 1; i <= m; i++)
    for (int j = i; j <= m; j++) { // 只有一个位置有原值，求前缀和后后面都有
      c[1][i][j] = 1;
      dp[1][i][j] = val[i] % MOD;
    }
  ans = dp[1][m][m] * fac[1] % MOD; // 记得 l = 1 的答案
  for (int k = 2; k <= 13; k++) {
    memset(c[k & 1], 0, sizeof(c[k & 1])); // 注意使用前清空
    memset(dp[k & 1], 0, sizeof(dp[k & 1]));
    for (int i = 2; i <= m; i++) {
      for (int j = 1; j <= i; j++) {
        if (val[i] % val[j])
          continue;
        int d = f(val[i] / val[j]);
        c[k & 1][i][j] = c[!(k & 1)][d][j - 1];
        dp[k & 1][i][j] =
            (val[j] % MOD * c[k & 1][i][j] + dp[!(k & 1)][d][j - 1]) % MOD;
      }
      for (int j = 1; j <= m; j++) {
        c[k & 1][i][j] = (c[k & 1][i][j] + c[k & 1][i][j - 1]) % MOD;
        dp[k & 1][i][j] = (dp[k & 1][i][j] + dp[k & 1][i][j - 1]) % MOD;
      }
    }
    ans = (ans + dp[k & 1][m][m] * fac[k]) % MOD;
  }
  cout << ans << '\n';
}
```

---

### 题解 15：题解：AT_abc461_f [ABC461F] Total Product is N

- 作者：int4399（UID 977901）
- 发布时间：2026-06-07 07:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tb5dz32c

题意：求所有满足：积为 $n$ 且互异的序列的和。

发现 $1$ 这个东西很烦，我们考虑最后插或不插一，那么最后的序列长度也会影响答案，设某个序列不考虑一的答案是 $S$，长度是 $L$，那么实际答案是 $S+(S+1)(L+1)=SL+2S+L+1$。则所有答案是 $\sum SL,\sum S,\sum L,C$，其中 $C$ 是总方案数，先假设序列有序，最后乘上阶乘即可。

那么这相当于一个 01背包，设 $f_{i,j}$ 表示选的数的积为 $i$，选的数的个数为 $j$ 的序列个数，同理，$g_{i,j}$ 表示该情况下的 $\sum S$。

转移很简单，就注意把 $d(n)$ 按大小排序一下。

最后的 $\sum S=\sum\limits_{i=1} g_{n,i}\times i!$，$\sum L=\sum\limits_{i=1} f_{n,i}\times i!\times i,\sum SL=\sum\limits_{i=1} i!\times g_{n,i}\times i,C=\sum\limits_{i=1} i!\times f_{n,i}$。输出答案即可，复杂度是 $O(d(n)^2\log n)$。

```
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int P=998244353,N=5025;
ll n,cnt,jc[N],f[N][20],g[N][20],ans,A,B,C,D;
vector<ll> d;
unordered_map<ll,int> mp;
void add(ll &x,ll y){x+=y;if(x>P) x-=P;}
int main(){
	cin>>n;
	if(n==1) return cout<<1,0;
	for(ll i=1;i*i<=n;i++)if(n%i==0){d.push_back(i);if(i*i!=n) d.push_back(n/i);}
	sort(d.begin(),d.end());
	for(ll v:d) mp[v]=cnt++;f[mp[1]][0]=1;
	for(int i=0;i<N;i++) jc[i]=!i?1:jc[i-1]*i%P;
	for(ll v:d)if(v^1)for(int i=d.size()-1;~i;i--)if(d[i]%v==0){
		ll p=d[i]/v,q=mp[p];
		for(int j=20;j;j--) add(f[i][j],f[q][j-1]),add(g[i][j],g[q][j-1]),add(g[i][j],v*f[q][j-1]%P);
	}for(int i=1;i<=20;i++){
		ll x=f[mp[n]][i],y=g[mp[n]][i];
		add(D,jc[i]*x%P),add(A,i*jc[i]%P*x%P),add(B,jc[i]*y%P),add(C,i*jc[i]%P*y%P);
	}ans=(D+B*2+C+A)%P;
	return cout<<ans,0;
}
```

---

