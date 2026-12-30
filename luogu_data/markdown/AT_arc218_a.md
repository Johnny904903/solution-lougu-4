# AT_arc218_a [ARC218A] Many Sets

- 难度：提高+/省选−（difficulty=4）
- 标签：组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc218_a

## 题目描述

给定 $N$ 个正整数序列，每个序列的长度为 $M$。第 $i$ 个序列记为 $A_i=(A_{i,1},A_{i,2},\dots,A_{i,M})$。

从这 $N$ 个序列中各选出一个元素，共有 $M^N$ 种选择方式。请计算在所有选择方式中，“所选元素中不同整数的个数”的总和，结果对 $998244353$ 取模。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$   $M$\
> $A_{1,1}$   $A_{1,2}$   $\dots$   $A_{1,M}$\
> $A_{2,1}$   $A_{2,2}$   $\dots$   $A_{2,M}$\
> $\vdots$\
> $A_{N,1}$   $A_{N,2}$   $\dots$   $A_{N,M}$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 2
1 3
2 3
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
2 2
1 1
1 2
```

### 样例输出 #2

```text
6
```

### 样例输入 #3

```text
3 5
3 1 3 4 2
5 2 1 2 3
4 6 2 5 6
```

### 样例输出 #3

```text
327
```

## 提示

**样例解释 1**

例如，如果选择了 $A_{1,1}$ 和 $A_{2,1}$，所选元素中有两个不同的整数：$1$ 和 $2$。

只有当选择 $A_{1,2}$ 和 $A_{2,2}$ 时，不同整数的个数为 $1$，而在其他三种情况下均为 $2$，因此答案为 $1 \times 1 + 3 \times 2 = 7$。

**数据范围**

- $1 \le N,M \le 500$
- $1 \le A_{i,j} \le NM$
- 所有输入值均为整数。

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ARC218A

- 作者：XXh0919（UID 814145）
- 发布时间：2026-05-04 07:22
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/5lud7jau

## 题意

给你 $n$ 个长度为 $m$ 的序列，你可以从这 $n$ 个序列里分别选出一个数，计算这些数中有多少个不同的。求这 $m^n$ 种选法中这些“不同数个数”的和是多少，答案对 $998244353$ 取模。

## 解法

常规套路。考虑到直接暴力枚举非常不可做，于是想到转化成每个数对答案的贡献。对于一个数 $x$，如果它在某一种选法里出现了，它就会对答案产生 $1$ 的贡献。所以可以得出 $x$ 的贡献就是包含 $x$ 的选法的数量。设它在第 $i$ 个序列中出现了 $c_{i, x}$ 次。发现正向统计不好做，于是正难则反，计算全部不包含 $x$ 的方案，第 $i$ 个序列有 $m-c_{i, x}$ 选法，所以总方案就是 $\prod_{i=1}^n(m-c_{i,x})$，所以 $x$ 对答案的贡献就是 $m^n-\prod_{i=1}^n(m-c_{i,x})$。

所以直接对每个数进行计算，最后把得到的贡献全部加起来即可，时间复杂度 $O(n^2m)$。

[AC submission.](https://atcoder.jp/contests/arc218/submissions/75482073)

---

### 题解 2：悲伤，悲痛，我永远无法原谅 ARC

- 作者：long__long（UID 1164409）
- 发布时间：2026-05-03 23:02
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ilw8b3bq

:::info[[我永远无法原谅 xxx（第二弹）](https://www.luogu.com.cn/article/k4w0ezeo)]
点击标题可以看见上一弹。第一弹没放图片，以后都会有了。

![](https://cdn.luogu.com.cn/upload/image_hosting/gz79yjol.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/60rpzf9i.png)

C 题怒交 8 发没过，A 题不知道干啥吃一发罚时。于是我的 AT rating 再也无法单调递增了。。。

但我不能找自己的原因。一定是因为 ARC，对，一定是因为 ARC 太坏了，出神秘交互，格式还说得不明不白浪费我时间。对，一定是因为 ARC。我永远无法原谅 ARC。

所以我要表示抗议，我才不去想 C 怎么做，我连多写一个 B 题的题解都不愿意。我永远无法原谅 ARC。
:::
简单题，但我仍吃一发罚时。

发现对于选出的 $N$ 个数整体并不好计算，于是考虑对每个值统计包含它的选择方案数。发现仍然不好计算，于是统计不包含它的选择方案数。然后发现好计算了，就是每个序列不为它的数的个数的乘积了，然后就做完了。

---

### 题解 3：题解：AT_arc218_a [ARC218A] Many Sets

- 作者：b1tset（UID 697898）
- 发布时间：2026-05-04 10:31
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ow4yow1v

:::success[[AT_arc218_a](https://www.luogu.com.cn/problem/AT_arc218_a)]{open}
有 $N$ 个长度为 $M$ 的数组，每次从每个数组中各挑一个数，计算挑出的 $N$ 个数里有多少个不同的值。求所有 $M^N$ 种挑法的“不同值个数”的总和（模 $998244353$）。
:::

### Solution to AT_arc218_a

存在 $O(NM)$ 做法，不过本质和 $O(N^2M)$ 相同。

考虑转成期望不同值个数乘总方案数。一个第 $i$ 行的数 $x$ 能对答案产生贡献当且仅当这个数在前 $i - 1$ 行丢没出现过，写成概率的形式就是 $\prod\limits_{j < i} \frac{m - cnt_{j, x}}{m}$，其中 $cnt_{j, x}$ 表示 $x$ 在第 $j$ 行的出现次数。根据这个式子直接做即可做到 $O(N^2M)$。

稍微动下脑筋可以发现我们可以动态地维护这个概率。令 $p_x$ 表示前 $i - 1$ 行都没出现 $x$ 的概率，即前文所述的 $\prod\limits_{j < i} \frac{m - cnt_{j, x}}{m}$，我们在第 $i$ 行可以进行如下更新：$p_x \leftarrow p_x \times \frac{m - cnt_{i,x}}{m}$，于是就实现了 $O(NM)$ 做法。

:::success[[$O(N^2M)$ Submission](https://atcoder.jp/contests/arc218/submissions/75483021)]
```cpp
// 一切肆无忌惮，终将加倍偿还。
// 只靠样例与自己。
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const int N = 500, mod = 998244353;
int a[N + 5][N + 5];
short cnt[N + 1][N * N + 1];
void add(int& x, const int& y) {
	x += y; if (x >= mod) x -= mod;
}
int qp(int a, int b) {
	int res = 1; while (b) {
		if (b & 1) res = 1ll * res * a % mod;
		b >>= 1, a = 1ll * a * a % mod;
	} return res; 
}
int main() {
	ios :: sync_with_stdio(0); cin.tie(0); cout.tie(0);
	int n, m; cin >> n >> m;
	int iv = qp(m, mod - 2);
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) {
			cin >> a[i][j];
		}
	}
	int E = 1;
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) cnt[i][a[i][j]]++;
		if (i == 1) continue ;
		for (int j = 1; j <= m; j++) {
			int p = 1;
			for (int k = 1; k < i; k++)
				p = 1ll * p * (m - cnt[k][a[i][j]]) % mod * iv % mod;
			add(E, 1ll * p * iv % mod);
		}
	}
	cout << 1ll * E * qp(m, n) % mod << '\n';
	return 0;
}
```
:::

:::success[[$O(NM)$ Submission](https://atcoder.jp/contests/arc218/submissions/75498433)]
```cpp
// 一切肆无忌惮，终将加倍偿还。
// 只靠样例与自己。
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const int N = 500, mod = 998244353;
int a[N + 5][N + 5], p[N * N + 5];
short cnt[N * N + 1];
void add(int& x, const int& y) {
	x += y; if (x >= mod) x -= mod;
}
int qp(int a, int b) {
	int res = 1; while (b) {
		if (b & 1) res = 1ll * res * a % mod;
		b >>= 1, a = 1ll * a * a % mod;
	} return res; 
}
int main() {
	ios :: sync_with_stdio(0); cin.tie(0); cout.tie(0);
	int n, m; cin >> n >> m;
	int iv = qp(m, mod - 2);
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= m; j++)
			cin >> a[i][j], p[a[i][j]] = 1;
	int E = 0;
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++)
			add(E, 1ll * p[a[i][j]] * iv % mod);
		for (int j = 1; j <= m; j++) ++cnt[a[i][j]];
		for (int j = 1; j <= m; j++) {
			if (cnt[a[i][j]]) p[a[i][j]] = 1ll * p[a[i][j]] * (m - cnt[a[i][j]]) % mod * iv % mod;
			cnt[a[i][j]] = 0;
		}
	}
	cout << 1ll * E * qp(m, n) % mod << '\n';
	return 0;
}
```
:::

---

### 题解 4：题解：AT_arc218_a [ARC218A] Many Sets

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-04 11:19
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/8cdfpiu6

心态爆炸，出题人卡带 $\log$ 的做法然后我用 `map` 吃了一罚，怒。虽然用 `map` 本来就挺傻逼的。

然后就是大家一定要提前把晚饭吃掉，不然你还将要和家人作战，吃到降低手速的 debuff。

---

对于所有选择的方案，考虑统计每个点的贡献。

我们把一种方案某个颜色的贡献扔到第一个出现的那个点上计算，显然没什么问题。

于是一个点产生贡献当且仅当前面没有选择过这种颜色的点，直接计算前面的合法排列选择数量，后面的没有要求任意取即可。

于是开桶存储每个排列每种颜色的数量可以 $O(n^3)$ 求出每个点的贡献，答案就是所有点的贡献和。

```cpp
#include<bits/stdc++.h>
#define eps (1e-12)
#define inf ((int)1e18)
#define lowbit(x) ((x)&(-(x)))
#define mod 998244353
#define int long long
#define N 100005
using namespace std;
inline char get_char(bool op);
inline int read();
inline void print(int x);
inline int qpow(int a,int b=mod-2);
inline int gcd(int a,int b);
int a[505][505];
int mp[505][505*505];
inline void solve(){
    int n,m;
    cin>>n>>m;
    int ans=0;
    for(int i=1;i<=n;i++)
    for(int j=1;j<=m;j++)
    cin>>a[i][j],mp[i][a[i][j]]++;
    for(int i=1;i<=n;i++)
    for(int j=1;j<=m;j++){
        int x=a[i][j];
        int sum=1;
        for(int k=1;k<i;k++)
        sum*=m-mp[k][x],sum%=mod;
        for(int k=i+1;k<=n;k++)
        sum*=m,sum%=mod;
        ans+=sum;
        ans%=mod;
    }
    cout<<ans;
}
signed main(){
    int t=1;
    // t=read();
    while(t--)solve();
    return 0;
}
inline int gcd(int a,int b){
    int flc=min(__builtin_ctz(a),__builtin_ctz(b)),tmp;
    b>>=__builtin_ctz(b);
    while(a){
        a>>=__builtin_ctz(a);
        tmp=b-a;
        if(a<b)b=a;
        a=abs(tmp);
    }
    return (b<<flc);
}
inline char get_char(bool op=1){
    if(op)return getchar();
    static char buf[1000000],*p1=buf,*p2=buf;
    return p1==p2&&(p2=(p1=buf)+fread(buf,1,1000000,stdin),p1==p2)?EOF:*p1++;
}
inline int read(){
    int sum=0,fish=1;
    char c=get_char();
    while((c<'0'||c>'9')&&c!='-')c=get_char();
    if(c=='-')fish=-1,c=get_char();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=get_char();
    return sum*fish;
}
inline void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
inline int qpow(int a,int b){
	int ans=1;
	while(b){
		if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
	}
	return ans;
}
// 然后还有，然后还有……

//「…………咦？」
// 提亚忒的话中断了。

// 从翠绿色的大眼睛，溢出了一颗泪珠。

//「啊，哈哈……等我一下，很快就会停了。」
// 她猛揉眼睛。

//「讨厌……我想起了好多事情……」
// 泪水接二连三的，扑簌簌的涌现。

//「借给阿尔蜜塔的书还没有要回来……我也跟优蒂亚越好要一起去看星星了……而且和迦娜的比赛，还没有分出胜负……」
// 每想起一件事情，就有一道泪珠落在铜板上。
```

---

### 题解 5：[AT_arc218_a] [ARC218A] Many Sets 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2026-05-04 13:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2h51qbqg

交换求和顺序，先枚举元素 $x$，再计算 $x$ 出现的方案数。

设 $x$ 在 $P_i$ 中出现的次数为 $B_{i,x}$。正难则反，考虑 $x$ 不出现的方案数，此时在 $P_i$ 中选有 $M-B_{i,x}$ 种方案，乘起来即可。

$$
\boxed{
\sum_{x=1}^{NM}\left(M^N-\prod_{i=1}^{N}\left(M-B_{i,x}\right)\right)}
$$

:::info[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
#define mp make_pair
using namespace std;
typedef long long ll;
typedef double db;
const ll maxn=300007,ee=1e18,p=998244353;
ll n,m,a[507][507],ans;
int pm[507][250007];
ll qpow(ll a,ll b){ll E=1; for(;b;b>>=1,a=a*a%p)if(b&1) E=E*a%p; return E;}
int main(void){
    //freopen("data.in","r",stdin);
    //freopen("data.out","w",stdout);
    ios::sync_with_stdio(0);
    cin>>n>>m;
    for(ll i=1;i<=n;i++){
    	for(ll j=1;j<=m;j++) cin>>a[i][j],pm[i][a[i][j]]++;
    }
	ll pw=qpow(m,n);
	for(ll x=1;x<=n*m;x++){
		ll s=1;
		for(ll i=1;i<=n;i++) s=s*(m-pm[i][x])%p;
		ans=(ans+pw-s+p)%p;
	}
	cout<<ans<<"\n";
    return 0;
}
```
:::

---

### 题解 6：题解：AT_arc218_a [ARC218A] Many Sets

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2026-05-04 10:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/22ohd0wn

简单题。~~依旧水咕值。~~

整体处理并不容易，于是我们考虑分颜色单独处理。遍历 $nm$ 种颜色，至少存在一次显然可以转化为全集减去不存在情况数，记当前颜色在每个序列中出现次数分别为 $cnt_i$，则该颜色贡献次数为 $m^n-\prod_{i=1}^m(m-cnt_i)$，对每种颜色贡献相加即可。预处理 $cnt_i$ 再遍历颜色暴力计算上述式子可以做到 $O(n^2m)$。

---

### 题解 7：题解：AT_arc218_a [ARC218A] Many Sets

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-05-04 07:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cqy27w05

赛时一开始想容斥，想了二十分钟发现被诈骗了。

我们直接对每一个数看看它在哪些选数方案中有贡献即可。一个数有贡献当且仅当它前面几行没有选过这个数，后面无所谓。

统计每一行某个数的出现次数，乘法原理即可。

时间复杂度 $O(N^2M)$。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 505, mod = 998244353;
int n, m;
int a[maxn][maxn], b[maxn][maxn * maxn];
inline int qpow(int x, int y) {
    int res = 1;
    while (y) {
        if (y & 1) res = res * x % mod;
        x = x * x % mod;
        y >>= 1;
    }
    return res;
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            cin >> a[i][j];
            b[i][a[i][j]]++;
        }
    }
    int ans = 0;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            int res = 1;
            for (int k = 1; k < i; k++) res = res * (m - b[k][a[i][j]]) % mod;
            // cout << "i: " << i << " j: " << j << " res: " << res << '\n';
            res = res * qpow(m, n - i) % mod;
            ans = (ans + res) % mod;
            // cout << "i: " << i << " j: " << j << " res: " << res << '\n';
        }
    }
    cout << ans;
    return 0;
}
```

:::

---

### 题解 8：题解：AT_arc218_a [ARC218A] Many Sets

- 作者：梦见云月（UID 920947）
- 发布时间：2026-05-04 14:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ij7fm9oa

大意了被卡了一发。

考虑一个数何时产生贡献。

当且仅当 $i$ 小于它且被选的位置都和它值不一样。

就是说，对于第 $i$ 行，对于 $j>i$ 这一行的某个元素 $x$，会有 $m-cnt_x$ 种情况使 $x$ 有贡献。

为了便于统计，我们不考虑 $k>j$ 的某行对 $j$ 中元素的影响，直接默认全选即可，毕竟后续的元素不会影响当前行某个元素的贡献。

从小到大边计算答案边更新即可。


代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
inline int ksm(int a,int x){
	int res=1;
	while (x){
		if (x&1){
			res=res*a%mod;
		}
		a=a*a%mod;
		x>>=1;
	}
	return res;
}
int n,m;
int a[505][505];
int key[250005];

int ans;
int M[4004];
int cnt[250005];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for (int i=1;i<=n;i++){
		for (int j=1;j<=m;j++){
			cin>>a[i][j];
		}
	}	
	for (int i=1;i<=n*m;i++){
		key[i]=1;
	}
	for (int i=0;i<=n;i++){
		M[i]=ksm(m,i);
	}
	for (int i=1;i<=n;i++){
		for (int j=1;j<=m;j++){
			ans=(ans+key[a[i][j]]*M[n-i]%mod)%mod;
			cnt[a[i][j]]++;
		}
	
		for (int j=1;j<=m*n;j++){
			if (cnt[j]){
				key[j]=(key[j]*(m-cnt[j]))%mod;
			}
			else{
				key[j]=(key[j]*m)%mod;
			}
			cnt[j]=0;
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 9：题解：AT_arc218_a [ARC218A] Many Sets

- 作者：ExoplanetaryMigrate（UID 1424067）
- 发布时间：2026-05-04 13:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/39dn2exy

对于每个数，如果它在序列 $a_i$ 中出现了 $c_i$ 次，那么就有 $\prod _{i=1}^n (m-c_i)$ 次从未出现，就有 $m^n- \prod _{i=1}^n (m-c_i)$ 次的贡献。对所有不同数值分别算贡献求和即可。

[Submission](https://atcoder.jp/contests/arc218/submissions/75482577)

---

### 题解 10：题解：AT_arc218_a [ARC218A] Many Sets

- 作者：Kaury（UID 970932）
- 发布时间：2026-05-04 09:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s86b0fyr

发现数字种类非常小，考虑拆一下贡献，我们枚举一下将作贡献的数字 $x$。当在任意一种合法方案中选了 $x$，那么必然这个 $x$ 和这个方案会贡献 $1$。

那问题就转化成对于一个数 $x$，求方案中包含 $x$ 的个数 $w(x)$，答案即是 $\sum\limits_{x} w(x)$。

而 $w(x)$ 的计算可以用所有方案减不合法方案，我们预处理一下每一行该数字 $x$ 的个数，然后强制让每一行不选 $x$（将不选放案连乘），具体实现可以看代码。

可能实现比较丑陋，时空复杂度均是 $n^3$ 量级。

:::success[代码]
```
#include <bits/stdc++.h>
using namespace std;
const int N = 501,mod = 998244353;
int n,m,cnt[N][N*N],a[N][N];
long long ans,jc=1;
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;++i) jc=jc*m%mod;
	for(int i=1;i<=n;++i){
		for(int j=1;j<=m;++j){
			cin>>a[i][j];
			++cnt[i][a[i][j]];
		}
	}
	for(int i=1;i<=n*m;++i){
		long long res=1;
		for(int j=1;j<=n;++j) (res*=(m-cnt[j][i])%mod)%=mod;
		(ans+=((jc-res)%mod+mod)%mod)%=mod;
	}
	cout<<ans;
	return 0;
}
```
:::

---

