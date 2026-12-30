# AT_arc224_f [ARC224F] AND/OR

- 难度：省选/NOI−（difficulty=6）
- 标签：组合数学, 位运算
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc224_f

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A = (A_1, A_2, \dots, A_N)$ 和一个整数 $K$。

初始时，$x=0$。对于 $i=1,2,\dots,N$，按顺序对每一个 $A_i$，选择以下两种操作之一：

- 操作 $1$：用 $x\,\mathrm{AND}\,A_i$ 替换 $x$；
- 操作 $2$：用 $x\,\mathrm{OR}\,A_i$ 替换 $x$。

其中，操作 $2$ 总共最多只能选择 $K$ 次。$\mathrm{AND}$ 表示按位与运算，$\mathrm{OR}$ 表示按位或运算。

设 $M$ 为所有操作结束后可能获得的 $x$ 的最大值。请你求出有多少种操作序列，能使最终的 $x$ 等于 $M$。答案对 $998244353$ 取模。

注意：当且仅当存在某个整数 $j$（$1 \leq j \leq N$），使得两个方案在第 $j$ 步选择的操作不同，那么这两个操作序列才被视为不同。

给定 $T$ 组测试数据，请分别求解。

什么是按位 $\mathrm{AND}$ 运算？对于非负整数 $A,B$，$A\,\mathrm{AND}\,B$ 定义如下：

- 在二进制下 $2^k$ 位的数字仅当 $A$ 和 $B$ 在对应位上都是 $1$ 时为 $1$，否则为 $0$。

例如，$3\,\mathrm{AND}\,5 = 1$（即二进制：$011\,\mathrm{AND}\,101=001$）。

什么是按位 $\mathrm{OR}$ 运算？对于非负整数 $A,B$，$A\,\mathrm{OR}\,B$ 定义如下：

- 在二进制下 $2^k$ 位的数字只要 $A$ 或 $B$ 在对应位为 $1$ 就为 $1$，否则为 $0$。

例如，$3\,\mathrm{OR}\,5=7$（即二进制：$011\,\mathrm{OR}\,101=111$）。

## 输入格式

输入通过标准输入给出，格式如下，其中 $\mathrm{case}_i$ 表示第 $i$ 个测试用例：

> $T$   $\mathrm{case}_1$   $\mathrm{case}_2$   $\vdots$   $\mathrm{case}_T$

每个测试用例给出如下数据：

> $N$   $K$   $A_1$   $A_2$   $\dots$   $A_N$

## 输出格式

输出共 $T$ 行。第 $i$ 行输出第 $i$ 个测试用例的答案。

## 样例

### 样例输入 #1

```text
5
5 3
3 7 1 2 6
1 1
1
10 8
3 1 4 1 5 9 2 6 5 3
10 5
227966327241983404 430356836747706085 918791034668488208 753980266897555955 1090352658151595591 1077218377572152409 641276315925917062 859382256805178767 103741332934325112 1090530740094421349
33 33
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
```

### 样例输出 #1

```text
3
1
26
1
603979768
```

## 提示

### 样例解释 1

该输入包含五个测试用例。

对于第一个测试用例，$M=7$，下列三种操作序列能使最终 $x=M$：

- 操作顺序为 $1,1,2,2,2$，$x$ 的变化过程为 $0 \to 0 \to 0 \to 1 \to 3 \to 7$。
- 操作顺序为 $1,2,1,2,2$，$x$ 的变化过程为 $0 \to 0 \to 7 \to 1 \to 3 \to 7$。
- 操作顺序为 $2,1,1,2,2$，$x$ 的变化过程为 $0 \to 3 \to 3 \to 1 \to 3 \to 7$。

对于第五个测试用例，答案需对 $998244353$ 取模。

### 数据范围

- $1 \le T \le 10^4$
- $1 \le K \le N \le 2 \times 10^5$
- $0 \le A_i < 2^{60}$
- 所有测试用例中 $N$ 之和不超过 $2 \times 10^5$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_arc224_f [ARC224F] AND/OR

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-07-22 15:14
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5apfalxr

气死了赛时过了 A~E 作业放了 F，遂补题解。

注意到我们肯定选最后的 $k$ 个作为我们或操作的对象。

原因是 `OR` 会让我们变成 $A_i$ 的超集，`AND` 会让我们变成 $A_i$ 的子集。

于是先得到我们的 $M = A_{N - K + 1} \operatorname{OR} A_{N - K + 2} \cdots \operatorname{OR} A_{N}$。

然后轻松的解决了最大值问题。

我们看看 $M = 0$，这个看起来很特殊。

我们发现不管怎么操作最大是是 $0$ 那么我们直接随便选 $0 \sim K$ 个就好了，答案是 $\sum\limits_{i = 0}^{K} C_{N}^{i}$。

然后好像没有什么头绪，我们来倒序模拟一下，当 $M \in A_N$ 时，我们可以在 $A_N$ 进行 $\operatorname{AND}$ 或者 $\operatorname{OR}$。

当我们选择了 $\operatorname{OR}$，由于 $M$ 是最大值，所以 $M = A_N$ 前面直接随便选即可。

当我们选择了 $\operatorname{AND}$，我们只需要前面选的是 $M$ 的超集。

否则，$M \notin A_n$，我们注意到这一位不能选择 $\operatorname{AND}$，因为选了会存在一个位置使得 $A_N$ 这一位是 $0$ 而 $M$ 这一位是 $1$，显然不可。

于是这一位会强制选择 $\operatorname{OR}$，要求前面选的是 $M - M \operatorname{AND} A_N$ 的超集，此时我们 $M \rightarrow M - M \operatorname{A_N}$。

然后照这样模拟下去，我们会发现，当我们遇到 $M \in A_i$，选择或操作的时候，我们往往前面可以随便选了，**即我们可以统计方案数了**。

否则我们的 $M$ 表示的就是，如果我们要达到最大值，$1 \sim i$ 必须选出一个 $M$ 的超集。

$M \in A_i$ 的时候如果我们选择或会发生什么。

此时只需要左边随便选，也就是 $1 \sim i - 1$ 中随便选出 $K - x - 1$ 个使用或操作，其中 $x$ 是 $i$ 右边，即 $i + 1 \sim n$ 中被强制选择人活操作的数量。

那么就是 $\sum\limits_{j = 0}^{K - x - 1} C_{i - 1}^{j}$。

然后我们为了方便，设 $G(i, j) = \sum\limits_{k = 0}^{j} C_{i}^{k}$。

于是 $G(i, j)$ 变成 $G(i, j - 1)$ 是可以快速计算的，我们主要来看 $G(i, j) \rightarrow G(i - 1, j)$：

$$
G(i, j) = G(i - 1, j - 1) + G(i - 1, j)
$$

于是：

$$
G(i, j) = 2G(i - 1, j) - C_{i - 1}^{j}
$$

于是：

$$
G(i - 1, j) = \frac{G(i, j) + C_{i - 1}^{j}}{2}
$$

这个式子显然就是非常好维护的东西。

好了事已至此放代码吧。

```cpp
#include <bits/stdc++.h>
using namespace std;

#define ll long long
#define int long long
#define pii pair<int, int>
#define pll pair<ll, ll>
#define fi first
#define se second
bool begin_mem;
const int N = 2e5 + 5, M = 1e6 + 5;
const int inf = 1e9, mod = 998244353;
const ll INF = 1e18;

int n, k, a[N], fac[N], inv[N];

int qpow(int a, int b){
	int res = 1;
	while (b){
		if (b & 1) res= 1ll * res * a % mod;
		a = 1ll * a * a % mod, b >>= 1;
	}
	return res;
}
int C(int n, int m){
	if (n < 0) return 0;
	if (m < 0) return 0;
	if (n < m) return 0;
	return 1ll * fac[n] * inv[m] % mod * inv[n - m] % mod;
}
int F(int n, int m){
	int res = 0;
	for (int i = 0; i <= m; i ++ ) res = (res + C(n, i)) % mod;
	return res;
}

void init(){
	fac[0] = 1;
	for (int i = 1; i < N; i ++ ) fac[i] = 1ll * fac[i - 1] * i % mod;
	inv[N - 1] = qpow(fac[N - 1], mod - 2);
	for (int i = N - 2; i >= 0; i -- ) inv[i] = 1ll * inv[i + 1] * (i + 1) % mod;
}
void solve(){
	cin >> n >> k;
	for (int i = 1; i <= n; i ++ ) cin >> a[i];
	
	int M = 0;
	for (int i = n - k + 1; i <= n; i ++ ) M |= a[i];
	
	if (M == 0){
		cout << F(n, k) << "\n";
		return ;
	}
	//cout << M << "(?) ";
	
	int now = F(n - 1, k - 1), ans = 0;
	int sth = k - 1;
	for (int i = n; i >= 1; i -- ){
		if ((M & a[i]) == M){
			ans = (ans + now) % mod;
			//ans = (ans + F(i - 1, sth)) % mod;
			//cout << "F(" << i - 1 << ", " << sth << ") ";
		}
		else{
			now = (now - C(i - 1, sth) + mod) % mod;
			sth -- ;
			M = M & (~a[i]);
			//cout << "chg " << M << " ";
		}
		if (i > 1){
			now = (now + C(i - 2, sth)) % mod;
			now = 1ll * now * ((mod + 1) / 2) % mod;
		}
	}
	cout << ans << "\n";
}

bool end_mem;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);

    init();
    int T = 1;
    cin >> T;
    while (T -- ) solve();

    cerr << "Memory AwA " << fixed << setprecision(13) << abs(&begin_mem - &end_mem) / 1024.0 / 1024.0 << " Mb.\n";
    cerr << "Memory AwA " << fixed << setprecision(13) << abs(&begin_mem - &end_mem) / 1024.0 / 1024.0 / 1024.0 << " Gb.\n";
}
```

:::info[思考过程]
```
/*
 * 
 * 注意到我们的最大值是 very easy
 * naive 的选最后 K 个数字
 * 这么 naive
 * 
 * 注意到最后要变成 M /ll
 * 我们考虑 N -> 1
 * 
 * M 动态变化
 * 
 * if (M \in a[i]){
 * 	choose and -> sth
 * 	choose or -> sth
 * }
 * else{
 * 	choose or
 * }
 * 
 * choose and: M -> M
 * choose or: M -> M and ~a[i]
 * 
 * 补的都补上！
 * 考虑 M \in a[i] 的时候，如果 choose or: M -> 0
 * 此时目标达成
 * 
 * 那么考虑右端的强制使用 or 次数
 * 我们注意到，如果一个位置你想并且可以终结，那么右边肯定每个都进了 if choose and 或 else choose or
 * 那么肯定可以统计 or 的次数，毕竟这些 or 都是强制的
 * 
 * 换句话说，选择在每个位置 i 终结 i + 1 ~ n 每个位置选择了 and 还是 or 都是已经确定了的
 * 那么有多少种左边的选择方案？
 * 我们设右边选了 x 次 or
 * 显然是 C(0 ~ K - x - 1, i - 1)
 * 那么 0 ~ K - x - 1 这个东西每次最多减少 1
 * 然后 C(sth, i) -> C(sth, i - 1)
 * 
 * C(sth, i) -> C(sth, i - 1) ???
 * 这是什么。
 * 
 * C(qwq, i) = C(qwq - 1, i) + C(qwq - 1, i - 1)
 * F(sth, i) = sigma (qwq <= sth) C(qwq, i)
 * F(sth, i) = F(sth - 1, i) + F(sth - 1, i - 1)
 * F(sth, i) = F(sth, i) - C(sth, i) + F(sth - 1, i - 1)
 * F(sth - 1, i - 1) =  C(sth, i)
 * ？什么东西
 * 
 * ???? 我他妈在干什么
 * C(i - 1, 0 ~ K - x - 1)?
 * 那么 K - X - 1 减少 1 显然是好做的。
 * 
 * F(i, sth) = sigma (qwq <= sth) C(qwq, i)
 * F(i, sth) -> F(i - 1, sth) ???
 * F(i, sth) = F(i - 1, sth - 1) + F(i - 1, sth)
 * F(i, sth) = 2F(i - 1, sth) - C(i - 1, sth)
 * F(i - 1, sth) = (F(i, sth) + C(i - 1, sth)) / 2
 * 
 * 将式子弄下来
 * 
 */
```
:::

---

### 题解 2：题解：AT_arc224_f [ARC224F] AND/OR

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-07-13 08:22
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/d4aal2j8

赛时因为 `1ll` 从 2800 掉到 2300，一气之下写了这篇题解。

## 题意

给你一个长为 $n$ 的序列 $A$ 和一个整数 $k$，初始有一个 $x=0$，需要从前往后对于每个数依次操作，每次可以选择令 $x \ \text{OR} \ a_i$，或者 $x \ \text{AND} \ a_i$，要求 $\text{OR}$ 的次数 $\le k$，求有多少种操作方案可以使得 $x$ 最大化。

## Solution

这道题并不难，考虑先找到最大值 $m$。

首先，对于每一个二进制位 $j$，若最后的 $k$ 个数的第 $j$ 位都是 $0$，那么 $m$ 的这一位不管怎么选都是 $0$，因为你要让后 $k$ 的数全是 $\text{OR}$，前面全是 $\text{AND}$，然而这样凑不出一个 $1$。

否则的话，这个位就一定可以被取到，我们只需要把后面的数全都取 $\text{OR}$ 即可。

那么我们就 $\mathcal O(n\log V)$ 找到了 $m$。

从后往前对于每一个 $i$ 分别考虑。

不包含在 $m$ 里的二进制位不管你怎么选都没什么关系，我们就只考虑在 $m$ 里的二进制位。

1. 若 $a_i$ 在 $m$ 中的二进制位有至少一个 $0$，那么这一个数一定是要 $\text{OR}$ 的，不然就取不到最大值，那么我们只需要更新 $m$，把已经满足条件的位去掉，并令 $k$ 减一，然后继续往前做。
2. 若 $a_i$ 在 $m$ 中的二进制位全 $1$，那么这个数可以 $\text{OR}$ 也可以 $\text{AND}$。
    + 如果选择 $\text{OR}$，那么不管前面如何选择都一定会达到最大值，方案数 $\displaystyle \sum_{j=0}^{k-1}\binom{i-1}{j}$。
    + 如果选择 $\text{AND}$，那么我们仍然只需要继续往前做即可。

复杂度 $\mathcal O(n^2)$，瓶颈在于计算组合数前缀和。

我们把每个贡献离线下来，然后用类似莫队的方式维护 $\displaystyle \sum_{i=0}^{r}\binom{l}{i}$。

这个东西比较典，不过我还是提一嘴。

考虑若 $r+1$，只需令 $sum=sum+\binom{l}{r+1}$。

若 $l+1$，思考组合数的转移过程，发现每一项都被多算一次，除了最后一项，即 $sum=2sum-\binom{l}{r}$。

这道题不需要莫队，因为对于 $l,r$ 都是单调递增的，复杂度 $\mathcal O(n)$。

十年 OI 一场空，不开 ll _____。

因此总复杂度为 $\mathcal O(n\log V)$。

::::success[Code]
```cpp
void add(ll &x,ll y){x+y>=mod?x+=y-mod:x+=y;}
void del(ll &x,ll y){x>=y?x-=y:x-=y-mod;}
bool cmp(node A,node B){return A.l<B.l;}
void solve(){
	scanf("%d%d",&n,&k);
	for(int i=1;i<=n;++i)	
		cin>>a[i];
	ull res(0);
	for(int j=59;j>=0;--j){
		int m=k+1;
		for(int i=n;i;--i)
			if((a[i]>>j)&1){
				m=n-i+1;
				break;
			}
		if(m>k)continue;
		res|=(1ull<<j);//!!!!!!!
	}
	if(!res){
		ll ans(0);
		for(int i=0;i<=k;++i)add(ans,C(n,i));
		printf("%lld\n",ans);
		return;
	}
	ll ans(0);
	Q=0;
	for(int i=n;i&&k;--i){
		bool flag(0);
		ull j=res;
		while(j){
			ull lw=j&(-j);
			if(a[i]&lw)j^=lw;
			else{
				flag=1;
				break;
			}
		}
		if(flag)--k,res^=(res&a[i]);
		else q[++Q]={i-1,min(i-1,k-1)};
	}
	sort(q+1,q+1+Q,cmp);
	int l(0),r(0);
	ll sum(1);
	for(int i=1;i<=Q;++i){
		while(l<q[i].l)add(sum,sum),del(sum,C(l,r)),++l;
		while(r<q[i].r)add(sum,C(l,++r));
		add(ans,sum);
	}
	printf("%lld\n",ans);
}
```

::::

---

### 题解 3：题解：AT_arc224_f [ARC224F] AND/OR

- 作者：Night_sea_64（UID 554145）
- 发布时间：2026-07-13 20:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/sw1vqzue

结束前两分钟极限通过。

首先你可能会考虑从高到低确定每一位是否填 $1$。然后发现不是很好处理，但是手玩的过程中可能会发现一个结论：只保留某个后缀中的数选择 $\text{OR}$，一定是最优方案之一。

证明：如果一个最优方案，其中位置 $i$ 是最后一个选择 $\text{AND}$ 的位置，且 $i$ 之前有选择 $\text{OR}$ 的位置。下面只考虑这个方案的答案中取到 $1$，但是只选位置 $i+1\sim n$ 无法取到 $1$ 的所有位。

- 如果 $a_i$ 的这些位全是 $1$，那么改为选择位置 $i$，前面的那些都不选了显然答案也是一样的；
- 如果 $a_i$ 的这些位有不是 $1$ 的，根据前提条件“只选位置 $i+1\sim n$ 无法取到 $1$”，说明这个位在位置 $i$ 被 $\text{AND}$ 了一下变成 $0$ 了，后面无法再变回 $1$，这与前提条件“这个方案的答案在这位取到 $1$”矛盾了。

所以很容易计算出 $M$，就是后 $k$ 个数或起来。接下来考虑求方案数。考虑计算出最大的 $pos$ 使得 $a_{pos}\sim a_n$ 或起来也是 $M$，这样可能 $k$ 个 $\text{OR}$ 的限制中还剩余一些没有用。

因为 $pos$ 是最大的，所以肯定存在一些答案中取 $1$ 的位但是在 $a_{pos+1}\sim a_n$ 上都取 $0$，称这些为“关键位”。若将 $pos+1\sim n$ 中一些位置变为选择 $\text{AND}$，则关键位在答案中就不能取 $1$ 了，所以只能在 $pos$ 及之前选择其它方案。

从 $pos$ 往前扫，现在扫到位置 $i$。

- 若位置 $i$ 的所有关键位都取 $1$，则它可以选择 $\text{AND}$，但是这样就要接着向前考虑；否则如果在这里选择 $\text{OR}$，那么前面彻底没限制了，可以瞎选，方案数形如 $\dbinom{i-1}{1}+\dbinom{i-1}{2}+\cdots+\dbinom{i-1}{x}$，其中 $x$ 是剩余可操作的数量。
- 否则这一个位置必须选择 $\text{OR}$，否则有些关键位就不能取 $1$ 了，将关键位除去那些在 $a_i$ 中取到 $1$ 的位，并将当前可用的 $\text{OR}$ 数减 $1$。

上述过程就可以计算出方案数了。其中需要涉及到组合数行前缀和的递推，其中两维的数值每次只会减 $1$。设 $s_{i,x}=\dbinom{i}{1}+\dbinom{i}{2}+\cdots+\dbinom{i}{x}$，则通过 $\dbinom{n}{m}=\dbinom{n-1}{m-1}+\dbinom{n-1}{m}$，可以推出 $s_{i-1,x}=\dfrac{s_{i,x}+\binom{i-1}{x}}{2}$。

时间复杂度为 $O(n)$。代码因为比赛最后非常急写得比较乱所以就不放了。

---

### 题解 4：题解：AT_arc224_f [ARC224F] AND/OR

- 作者：CommandSR（UID 844860）
- 发布时间：2026-09-04 20:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0gpoc7l7

对着这个题肘击了几个小时，最后还是发现自己思维过于混乱，不知为何做出了 NOIP2025T2 的感觉。

思维链较长，非常好的题。

## Solution

首先考虑什么时候取到最大值。

随便手玩一下就可以发现最大值一定是最后 $k$ 个数 $\text{OR}$ 起来（不足 $k$ 就 $n$ 个）。证明很简单，你考虑把中间某一个数换成前面的，可能会存在某一位的 $1$ 被删掉的这一位 $\text{AND}$ 成了 $0$。最后的值只会变小。

记最大值为 $m$，接着考虑什么样的序列能取到这个 $m$。

拆位，若某一位想要变成 $1$，需要 $\text{OR}$ 上一个 $1$，并且保证后面遇到 $0$ 时操作都是 $\text{OR}$。

下面“选”，指一个数对应的操作为 $\text{OR}$。

这样就会出现一些数是必选的，如果不选，某一位就取不到最大值。注意，这里和下文的“必选”都指考虑从当前数开始的后面的待选择数（在位置上是前缀），当前数是必选的，而非全局必选。

考虑怎么得到这些必选的数。首先求出 $m$，然后倒着考虑每个数。我们称 $m$ 第 $j$ 位为 $0$ 表示第 $j$ 位“有了保障”。即第 $j$ 位本来就是 $0$，或者有一个必选的数或了上去，使得第 $j$ 位最后一定为 $1$。

若当前 $m$ 第 $j$ 位为 $1$，$a_i$ 第 $j$ 位为 $0$，那么 $a_i$ 是必选的。

若 $a_i$ 是必选的，且 $a_j$ 和 $m$ 第 $j$ 位都是 $1$，则可以将 $m$ 第 $j$ 位设为 $0$，表示这一位“有了保障”。

这一步需要枚举 $i,j$，直接做是 $O(n\log V)$，已经可以接受，但是巧用位运算性质可以做到 $O(n)$。

接下来需要计数，枚举最后一个被选的“非必选”数 $i$，则当前方案数为 $\sum_{j=0}^{k-1-s_i}\binom{i-1}{j}$，其中 $s_i$ 表示 $[i,n]$ 必选的数的个数。我们钦定这个后缀的必选的数全部选上，这样做一定可以保证取到最大值，因此前面的数就可以随便选了。

::::info[为什么这样钦定一定能够取到最大值]{open}
你担心的是，某一位上，后面的必选数全是 $0$，但是这个 $i$ 既然可以成为非必选数，那么 $a_i$ 的第 $j$ 位就一定是 $1$。
::::

这样直接做是 $O(n^2)$ 的，但是我们发现 $k-1-s_i$ 和 $i$ 都是单调的，所以可以维护两个指针做到均摊 $O(n)$。

具体地，设 $f(x,y)=\sum_{j=0}^{y}\binom{x}{y}$，类似莫队更新那样移动指针：

$$f(x,y+1)=f(x,y)+\binom{x}{y+1}$$
$$f(x,y-1)=f(x,y)-\binom{x}{y}$$
$$f(x+1,y)=2f(x,y)-\binom{x}{y}$$
$$f(x-1,y)=\frac{f(x,y)+\binom{x-1}{y}}{2}$$

第三个式子的依据是 $\binom{i}{j}=\binom{i-1}{j}+\binom{i-1}{j-1}$。第四个式子是由第三个式子推出来的。

实现方式不同，时间复杂度 $O(n)$ 或 $O(n\log V)$。

## Code

时间复杂度 $O(n\log V)$ 版本。

```cpp
// Code By CommandSR (uid 844860)
#include <bits/stdc++.h>
#define int long long
#define pb push_back
#define sz(x) ((int)x.size())
#define F(i,a,b) for (int i=(a);i<=(b);++i)
#define D(i,a,b) for (int i=(a);i>=(b);--i)
#define FIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
using namespace std;
const int mod = 998244353, inv2 = 499122177, N = 2e5 + 5;
int n, k, a[N], fac[N], invf[N], val, sp[N], l, r;
bool p[N];
int qpow(int x, int k) {
	int res = 1;
	while (k) {
		if (k & 1) res = res * x % mod;
		x = x * x % mod, k >>= 1;
	}
	return res;
}
void shushu(int n) {
	fac[0] = 1;
	F(i, 1, n) fac[i] = fac[i - 1] * i % mod;
	invf[n] = qpow(fac[n], mod - 2);
	D(i, n - 1, 0) invf[i] = invf[i + 1] * (i + 1) % mod;
}
int C(int n, int m) {
	return (n < m ? 0 : fac[n] * invf[m] % mod * invf[n - m] % mod);
}
void calc(int x, int y) {
	while (r > y) val = (val - C(l, r) + mod) % mod, --r;
	while (l < x) val = (val * 2 % mod - C(l, r) + mod) % mod, ++l;
	while (r < y) ++r, (val += C(l, r)) %= mod;
	while (l > x) --l, val = (val + C(l, r)) * inv2 % mod;
}
void sol() {
	cin >> n >> k; val = 1, l = 0, r = 0;
	F(i, 1, n) cin >> a[i];
	int m = 0;
	D(i, n, max(1ll, n - k + 1)) m |= a[i];
	int cur = m, ans = 0; sp[n + 1] = 0;
	D(i, n, 1) {
		bool flag = 0;
		F(j, 0, 60) if ((cur & (1ll << j)) && !(a[i] & (1ll << j))) flag = 1;
		if (flag) F(j, 0, 60) if ((cur & (1ll << j)) && (a[i] & (1ll << j))) cur ^= (1ll << j);
		sp[i] = sp[i + 1] + (p[i] = flag);
	}
	if (sp[1] <= k && !cur) ++ans;
	D(i, n, 1) if (!p[i]) {
		if (k - 1 - sp[i] < 0) break;
		calc(i - 1, k - 1 - sp[i]);
		(ans += val) %= mod;
	}
	cout << ans << '\n';
}
signed main() {
	shushu(200000);
	FIO int T = 1; cin >> T; F(_, 1, T) sol();
	return 0;
}
```

---

### 题解 5：ARC224 F AND/OR

- 作者：TernaryTree（UID 362750）
- 发布时间：2026-07-12 23:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ch24en19

退役选手娱乐开题。

显然最后 $K$ 个都是 `OR` 取到最大。

考虑状态 $(i,T,k)$ 表示前 $i$ 个数，要用不超过 $k$ 个 `OR` 凑出 $T$ 的超集的方案数。

如果 $i$ 处取了 `AND`，说明 $a_i$ 一定是 $T$ 的超集，转移到 $(i-1,T,k)$。

如果 $i$ 处取了 `OR`，则转移到 $(i-1,T/(T\cap a_i),k-1)$。

然而注意到 $a_i$ 是 $T$ 的超集时后者已经合法，不需要转移到一个状态，而是可以简单地计算组合数前缀和。

所以一个状态可以转移到另一个唯一的状态。

然后只要算 $\Theta(n)$ 个上指标和求和范围都单调的组合数前缀和。

使用经典莫队式转移即可。复杂度线性。

[Code](https://www.luogu.com.cn/paste/dm5g1wky)

---

### 题解 6：题解：AT_arc224_f [ARC224F] AND/OR

- 作者：cheng2010（UID 1045879）
- 发布时间：2026-07-13 15:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/re5ihvol

评价为小于昨天的 G。

先想 $M$ 怎么得到，我们有 $a \ \mathrm{AND}\ b \ \mathrm{OR}\ c\ge a \ \mathrm{OR}\ b \ \mathrm{AND}\ c$，于是先与再或得到 $M$，现在我们要求方案出 $M$。

正着做非常困难，我们啥也不知道。

于是考虑倒着做，发现好处是前面选的不会对后面选的造成影响，也就是如果我们选了或，它的某一个位为 $1$，那么最后的得到的数这一位也会是 $1$。

于是令 $f_{S_1,S_2,k}$ 为当前选了 $k$ 个状态为 $S_1,S_2$ 的方案数。

其中，$S_1$ 某一位为 $1$ 代表着这一位的 $1$ 还需要被钦定，$S_2$ 某一位为 $1$ 代表着这一位的 $0$ 还需要被钦定。

直接枚举转移即可，用 map 维护即可避免空间问题。

然后考虑一个优化，如果 $S_1,S_2$ 都是 $0$ 了，则后面随便填，直接组合数，于是状态数是 $O(n \log V)$ 的，因为一位只会被钦定一次。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int Mod=998244353;
const int N=1e6+7;
int fac[N],inv[N];
int pre[N];
inline int ks(int a,int b)
{
	int res=1;
	a%=Mod;
	while(b)
	{
		if(b&1)res=res*a%Mod;
		a=a*a%Mod;
		b>>=1;
	}
	return res;
}
inline int C(int n,int m)
{
	if(m<0||m>n)return 0;
	return fac[n]*inv[m]%Mod*inv[n-m]%Mod;
}
inline int calc(int x,int y)
{
	if(y<0)return 0;
	if(y>=x)return ks(2,x);
	return pre[y];
}
int a[N];
void solve()
{
	int n,m;
	cin>>n>>m;
	int M=0;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		if(i>n-m)M|=a[i];
	}
	map<tuple<int,int,int>,int>f;
	long long U=((1LL<<60)-1);
	f[{M,(~M)&U,0}]=1;
	int ans=0;
	for(int i=n;i>=1;i--)
	{
		map<tuple<int,int,int>,int>g;
		int sum=0;
		for(int j=0;j<=m;j++)
		{
			sum=(sum+C(i-1,j))%Mod;
			pre[j]=sum;
		}
		for(auto const&[S,v]:f)
		{
			auto[T1,T0,k]=S;
			if((a[i]&T0)==0)
			{
				if(k+1<=m)
				{
					if(!(T1&~a[i])&&!T0)ans=(ans+v*calc(i-1,m-k-1))%Mod;
					else g[{T1&~a[i],T0,k+1}]=(g[{T1&~a[i],T0,k+1}]+v)%Mod;
				}
			}
			if(!(T1&~a[i]))
			{
				if(!T1&&!(T0&a[i]))ans=(ans+v*calc(i-1,m-k))%Mod;
				else g[{T1,T0&a[i],k}]=(g[{T1,T0&a[i],k}]+v)%Mod;
			}
		}
		f=g;
	}
	for(auto const&[S,v]:f)
	{
		auto[T1,T0,k]=S;
		if(T1==0&&k<=m)
			ans=(ans+v)%Mod;
	}
	cout<<ans<<"\n";
}

signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	fac[0]=1;
	inv[0]=1;
	for(int i=1;i<N;i++)
	{
		fac[i]=fac[i-1]*i%Mod;
		inv[i]=ks(fac[i],Mod-2);
	}
	int T;cin>>T;
	while(T--)solve();
}
```
:::

但这样是 $O(nm)$ 的，考虑优化。

观察代码，发现瓶颈在于组合数。

我们很快可以发现发现是[经典的下指标求和](https://www.luogu.com.cn/article/xypg20ht)，于是直接莫队做，由于指针移动只有 $1$，这一部分是 $O(n)$ 的。

于是就做完了。

---

### 题解 7：AT_arc224_f

- 作者：_O_v_O_（UID 782941）
- 发布时间：2026-07-12 23:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bo4f10uk

我是 zako。

显然 $m$ 为最后 $K$ 个数的或和。

注意到假如在一个 $i$ 做一个 AND 且 $i$ 后面全做了 OR，那么需要满足这个 $[i,n]$ 后缀或和为 $m$。正确性手摸易得。此时 $[i,n]$ 效果等价于 $x$ 按位或了 $[i+1,n]$ 的或和，即去掉 $i$ 效果还是一样。

于是做完了，考虑从后往前看待每次操作那么我们将题意转化为：

- 有一个变量 $x$，从后往前考虑 $a_i$。
- 如果 $x\operatorname{OR} a_i=m$，贡献为 $\sum_{j=0}^k {i-1\choose j}$。
- 否则 $k\gets k-1$。

难点在于 $\sum_{j=0}^k {i-1\choose j}$，由于 $i,k$ 总变化都是 $O(n)$ 的，所以这是 [组合求和](https://www.luogu.com.cn/article/xypg20ht)，做完了。

---

### 题解 8：AT_arc224_f [ARC224F] AND/OR

- 作者：Cute_Fish（UID 1121412）
- 发布时间：2026-10-06 10:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gd7osc4a

counting 好题喵。

观察到 $a \operatorname{AND} b\operatorname{OR} c\ge a\operatorname{OR} b\operatorname{AND} c$ 所以可得 $M=A_N\operatorname{OR} \dots \operatorname{OR} A_{N-K+1}$。

然后发现就做不下去了，直接正着计数啥都不知道，所以考虑倒着做。设当前考虑到 $i$，那么有两种情况：

- 若 $M\in A_i$，则可以选择 $\operatorname{OR}$ 或 $\operatorname{AND}$。
     + 选择 $\operatorname{OR}$。那么前面就可以随便选，方案数为 $\sum_{j=0}^{K-1} \dbinom{i-1}{j}$。
     + 选择 $\operatorname{AND}$。则要求前面选的数是 $M$ 的超集，继续往前扫算贡献。
- 若 $M\notin A_i$ 则必须选 $\operatorname{OR}$。 直接令 $M\leftarrow M-(M\operatorname{AND} A_i),K\leftarrow  K-1$，还要求前面选的都是 $M$ 的超集，同理，接着扫下去算贡献即可。

直接做是 $O(n^2)$ 的，发现瓶颈在于计算 $\sum_{j=0}^{K-1} \dbinom{i-1}{j}$，又注意到往前扫的时候 $K,i$ 单调递减，那么可以利用类似莫队的方法算贡献，容易做到时空线性。

---

### 题解 9：题解：AT_arc224_f [ARC224F] AND/OR

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-08-27 10:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mg300xma

下文将原文所有大写字母小写化处理。
## 如何求 $m$？
首先把 $a$ 二进制分解，显然的贪心是每次都让首位最大，考虑第一位，最后若干个数若是极大的 $0$ 连续段，便考虑能不能用若干个或把第一位出现的最后一个 $1$ 保留下来，若可以，则消耗次数，然后递归处理下一位。\
发现，这样做，$m$ 显然等于最后 $k$ 个数的或和。
## 必须选择的 $a$ 中的数
将这种状态称为 locked。\
从后往前考虑到第 $i$ 位，若此时选择了与，会不会导致后缀不等于 $m$，如果会，则该数 locked，否则，若该位选择或那么其前面的数无论或还是与都是合法的。
## 答案统计
显然遍历每个 unlocked 的数，然后让此位或，则后面的已经是确定的，前面的若干个数用组合数枚举一下即可，具体地，设当前位为 $i$，前面可用 $j$ 个（包括自己），答案即为：
$$\sum_{l=0}^{j-1}\binom{i-1}{l}$$
发现，每个位置都是一段组合数的前缀，这个东西可以用类似莫队均摊 $O(1)$ 维护：\
设 $s(x,y)=\sum\limits_{i=0}^{y}\binom{x}{i}$。
$$s(x,y+1)=s(x,y)+\binom{x}{y+1}$$
$$s(x,y-1)=s(x,y)-\binom{x}{y}$$
$$s(x+1,y)=\sum\limits_{i=0}^{y}\binom{x+1}{i}=\sum\limits_{i=0}^{y}(\binom{x}{i}+\binom{x}{i-1})=2s(x,y)-\binom{x}{y}$$
$$s(x,y)=2s(x-1,y)-\binom{x-1}{y},s(x-1,y)=\frac{s(x,y)+\binom{x-1}{y}}2$$
最后还有一种情况就是所有 unlock 的数全部与。
## code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+50,mod=998244353,inv2=499122177;
int qpow(int x,int y){
	int res=1;
	while(y){
		if(y&1)res=res*x%mod;
		x=x*x%mod,y/=2;
	}
	return res;
}
int fac[N],ifac[N];
int C(int n,int m){
	if(n<0||m<0||n<m)return 0;
	return 1ll*fac[n]*ifac[m]%mod*ifac[n-m]%mod;
}
void init(){
	fac[0]=1;
	for(int i=1;i<=2e5;i++){
		fac[i]=fac[i-1]*i%mod;
	}
	ifac[N-50]=qpow(fac[N-50],mod-2);
	for(int i=2e5-1;i>=0;i--){
		ifac[i]=ifac[i+1]*(i+1)%mod;
	}
}
int val=1,p=0,q=0;
void move(int x,int y){//p->x,q->y
	while(q>y){
		val=(val-C(p,q)+mod)%mod,q--;
	}
	while(p<x){
		val=(2*val%mod-C(p,q)+mod)%mod,p++;
	}
	while(q<y){
		val=(val+C(p,q+1))%mod,q++;
	}
	while(p>x){
		val=(val+C(p-1,q))%mod*inv2%mod,p--;
	}
}
int T,n,k,a[N],suf[N],sum[N];
bool locked[N];
void solve(){
	scanf("%lld%lld",&n,&k);
	for(int i=1;i<=n;i++){
		scanf("%lld",&a[i]);
	}
	fill(locked,locked+n+2,false);
	fill(sum,sum+n+2,0);
	suf[n+1]=0;
	for(int i=n;i>=1;i--){
		suf[i]=(a[i]|suf[i+1]);
	}
	int m=suf[max(1ll,n-k+1)],ans=0,u=m;
	for(int i=n;i>=1;i--){
		if((u&(~a[i]))!=0){
			locked[i]=true;
			u=(u&(~a[i]));
		}
		sum[i]=sum[i+1]+locked[i];
	}
	for(int i=n;i>=1;i--){
		if(locked[i])continue;
		int req=k-sum[i]-1;
		if(req<0)continue;
		move(i-1,req);
		ans=(ans+val)%mod;
	}
	if(u==0&&sum[1]<=k){
		ans=(ans+1)%mod;
	}
	printf("%lld\n",ans);
}
signed main(){
	init();
	scanf("%lld",&T);
	while(T--){
		solve();
	}
}
```

---

### 题解 10：题解：AT_arc224_f [ARC224F] AND/OR

- 作者：Wxb2010（UID 1415227）
- 发布时间：2026-07-14 19:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1z42qb89

喜闻乐见最大化加计数。

赛时最后十分钟胡了一个思路，结果调了若干小时……

首先由按位与、按位或得到启示，猜想需要按二进制位拆分。这里，使用一个 $O(n\log{A})$ 的数组 $E_{i,j}$ 存下所有在第 $i$ 位为 $1$ 的下标。

随后，可以观察到，后面的影响力比前面的要强，考虑倒着做。

记 $lst_i$ 为二进制下第 $i$ 位为 $1$ 的最大的下标。称一个二进制位可获得，当且仅当 $n-lst_i+1\le K$。记 $mn$ 为所有可获得的二进制位对应的 $lst$ 的最小值。

根据最大化，二进制位能获得就获得，那么，为了保住 $lst=mn$ 的二进制位，$(mn,n]$ 部分需要选或。

然后讨论 $mn$ 位的数是否选择或，选或，则有一个组合数前缀和；选与，则向前考虑，重新设定 $n,k$，更新 $lst$，同时限定**可获得**需要 $lst=mn$，否则置 $lst$ 为 $-1$ 表示舍弃（已经不可能获得了）。

至于组合数前缀和，可以莫队求解，[参见此题](https://atcoder.jp/contests/abc463)。在此处，由于 $n,k$ 双单调，可以做到线性时间。

综上，可以在 $O(n\log{A})$ 其中 $A=2^{60}$ 的时空复杂度内解决。

实现细节：对于 $M=0$ 的情况要特殊考虑，或者像参考代码中一样操作。[这个帖子](https://www.luogu.com.cn/discuss/1321998)里是本人踩过的坑，可以用于自测。

:::info[code]
```cpp
#include<bits/stdc++.h>
#include<atcoder/modint>
using mint=atcoder::modint998244353;
using namespace std;
namespace fastIO{
    #define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,IO,stdin))==rp1?EOF:*rp1++)
    #define pc(a) ((wrp==obuf+IO&&(fwrite(obuf,1,IO,stdout),wrp=obuf)),(*wrp++)=a)
    const int IO=1<<22;
    char buf[IO+1],obuf[IO+1],*wrp=obuf,*rp1,*rp2;
    template<typename qwq>inline void read(qwq &a){
        a=0;int c=gc();
        while(!isdigit(c)) c=gc();
        while(isdigit(c)) a=10*a+c-'0',c=gc();
    }
    template<typename qwq>inline void write(qwq x,char c=' '){
        int sk[20],top=0;
        do{
            sk[++top]=x%10,x/=10;
        }while(x);
        while(top) pc(sk[top--]+'0');
        pc(c);
    }
    #undef pc
    #undef gc
};using namespace fastIO;

const int N=200005;
mint fac[N],inv[N],ans,now;
int Tcnt,n,K,lst[62],E[62][N],mn,tp;
pair<int,int>B[N];
long long A[N];

inline mint C(int a,int b){
    return fac[a]*inv[b]*inv[a-b];
}

inline void cmin(int &a,int b){(a>b)&&(a=b);}

void solve(){
    read(n),read(K),mn=n+1,memset(lst,0,sizeof(lst));
    for(int i=1;i<=n;i++) read(A[i]);
    for(int j=0;j<=60;j++){
        for(int i=1;i<=n;i++){
            if((A[i]>>j)&1) E[j][++lst[j]]=i;
        }
        if(n-E[j][lst[j]]+1<=K) cmin(mn,E[j][lst[j]]);
    }//(mn,n] 这一段必选，能承担就承担，假装有 n+1 位，便于处理全 0 的情况
    for(now=1,n++,K++;mn<=n&&mn;){//mn 位上的是否选择需要进行分类讨论
        K-=(n-mn),n=mn-1,B[++tp]={n,K-1};//记录下一个前缀和
        for(int i=0,tmp=mn;i<=60;i++){
            if(E[i][lst[i]]!=tmp){E[i][lst[i]]=-1;continue;}//这一位已经不用处理了，注意要销毁
            while(E[i][lst[i]]>n) lst[i]--;//把 >n 的弹出
            if(lst[i]&&n-E[i][lst[i]]+1<=K) cmin(mn,E[i][lst[i]]);
            else mn=0;//说明不选当前位就无法得到妥善处理
        }
    }//\sum_{i=0}^kk C(nn,i);
    for(int i=tp,nn=0,kk=0;i>=1;i--){//n,k 双单调
        cmin(B[i].second,B[i].first);//避免 kk 比 nn 大
        while(nn<B[i].first) now=2*now-C(nn,kk),nn++;
        while(kk<B[i].second) now+=C(nn,++kk);
        ans+=now;
    }
    printf("%d\n",ans.val()),ans=0,tp=0;
}

int main(){
    fac[0]=1;
    for(int i=1;i<=N-2;i++) fac[i]=fac[i-1]*i;
    inv[N-2]=fac[N-2].inv();
    for(int i=N-2;i>=1;i--) inv[i-1]=inv[i]*i;
    for(read(Tcnt);Tcnt;Tcnt--) solve();
    return fwrite(obuf,1,wrp-obuf,stdout),0;
}

/*
1
8 5
479004659 53457442 476251119 71915960 507657416 514794696 849897657 469218771 
*/
```
:::

---

### 题解 11：题解：AT_arc224_f [ARC224F] AND/OR

- 作者：xingtiankai2023（UID 1217682）
- 发布时间：2026-07-14 18:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wf97rg7a

因为 $(a \operatorname{AND} b) \operatorname{OR} c \ge c,(a \operatorname{OR} b) \operatorname{AND} c \le c$，所以 $M = $ 最后 $K$ 个数的按位或和。  
考虑从后往前遍历数组，并维护还未确定好的数位，**后面只需要考虑未确定的数位**，当遍历到 $i$ 时：  
1.  若 $M$ 为 $1$ 的数位都已确定，则前面可以随便选，直接计算并返回。
2.  若 $A_i$ 中存在某数位为 $0$，而 $M$ 为 $1$，则 $A_i$ 只能是 $\operatorname{OR}$ 操作，同时确定 $A_i$ 中所有为 $1$ 的数位。
3.  若 $A_i$ 中存在某数位为 $1$，而 $M$ 为 $0$，则 $A_i$ 只能是 $\operatorname{AND}$ 操作，同时确定 $A_i$ 中所有为 $0$ 的数位。
4.  若 $A_i$ 中的所有数位都和 $M$ 一样，若 $A_i$ 选择 $\operatorname{OR}$ 操作，则前面可以随便选，直接计算即可，若 $A_i$ 选择 $\operatorname{AND}$ 操作，则确定 $A_i$ 中所有为 $0$ 的数位，并继续遍历。
5.  若 $A_i$ 中存在某数位为 $0$，而 $M$ 为 $1$，且 $A_i$ 中存在某数位为 $1$，而 $M$ 为 $0$，无解。

综上我们发现遍历的时候只需要维护一个状态，并计算 $\sum_{i = 0}^a\binom{b}{i}$ 即可。但是如果每次都是情况 $4$，仍然需要计算 $n$ 次，直接计算依然是 $O(n^2)$ 的，但注意到：
$$\begin{align*}
\sum_{i = 0}^a\binom{b}{i}
&= \binom{b}{0} + \sum_{i = 1}^a(\binom{b - 1}{i} + \binom{b - 1}{i - 1}) \\
&= \binom{b}{0} - \binom{b - 1}{0} - \binom{b - 1}{a} + \sum_{i = 0}^a\binom{b - 1}{i} + \sum_{i = 0}^a\binom{b - 1}{i}
\end{align*}$$
即
$$\sum_{i = 0}^a\binom{b - 1}{i}=\frac{\sum_{i = 0}^a\binom{b}{i}+\binom{b - 1}{a}}{2}$$
递推时维护即可。  
时间复杂度 $O(n)$。
```
// learn from https://atcoder.jp/contests/arc224/editorial/22648
#include<iostream>
using namespace std;
#define ll long long
#define inf 0x7fffffffffffffff
int read() {
	int x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}
ll readll() {
	ll x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}
const int N = 2e5 + 10;
const int mod = 998244353;
int quick_pow(ll base,int eps) {
    ll ans = 1;
    for (; eps; eps >>= 1) {
        if (eps & 1) ans = ans * base % mod;
        base = base * base % mod;
    }
    return ans;
}
int fac[N],ifac[N];
void init(int n) {
    fac[0] = 1;
    for (int i = 1; i <= n; i++) fac[i] = (ll)fac[i - 1] * i % mod;
    ifac[n]  = quick_pow(fac[n],mod - 2);
    for (int i = n; i >= 1; i--) ifac[i - 1] = (ll)ifac[i] * i % mod;
}
int C(int n,int m) {
    if (n < 0 || m < 0 || n < m) return 0;
    return (ll)fac[n] * ifac[m] % mod * ifac[n - m] % mod;
}
int T;
int n,k;
ll m;
ll a[N];
int calc(int pos,ll f,int num,int sum) {
    if ((f & m) == m) {
        return sum;
    }
    if (pos == 0) {
        return 0;
    }
    ll now = f ^ inf;
    bool v1 = ((m & now) | (a[pos] & now)) != (m & now);
    bool v2 = ((m & now) & (a[pos] & now)) != (m & now);
    int ans = 0;
    if (v1 && v2) {
        return 0;
    }
    else if (v1) { // &
        f |= (a[pos] & now) ^ now;
        sum = (ll)(sum + C(pos - 1,num)) * ifac[2] % mod;
        ans = calc(pos - 1,f,num,sum);
    }
    else if (v2) { // |
        if (num == 0) {
            return 0;
        }
        f |= a[pos] & now;
        sum = (ll)(sum + C(pos - 1,num)) * ifac[2] % mod;
        sum = sum - C(pos - 1,num);
        if (sum < 0) sum += mod;
        num--;
        ans = calc(pos - 1,f,num,sum);
    }
    else {
        ans = calc(pos - 1,f | ((a[pos] & now) ^ now),num,(ll)(sum + C(pos - 1,num)) * ifac[2] % mod);
        if (num == 0) {
            return ans;
        }
        f |= a[pos] & now;
        sum = (ll)(sum + C(pos - 1,num)) * ifac[2] % mod;
        sum = sum - C(pos - 1,num);
        if (sum < 0) sum += mod;
        num--;
        ans += calc(pos - 1,f,num,sum);
        if (ans >= mod) ans -= mod;
    }
    return ans;
}
int solve() {
    n = read(),k = read();
    for (int i = 1; i <= n; i++) {
        a[i] = readll();
    }
    m = 0;
    for (int i = n - k + 1; i <= n; i++) {
        m |= a[i];
    }
    int sum = 0;
    for (int i = 0; i <= k; i++) {
        sum += C(n,i);
        if (sum >= mod) sum -= mod;
    }
    return calc(n,0,k,sum);
}
int main() {
    init(N - 10);
    T = read();
    while (T--) {
        cout << solve() << "\n";
    }
    return 0;
}
```

---

### 题解 12：题解：AT_arc224_f [ARC224F] AND/OR

- 作者：xiaosi4081（UID 343531）
- 发布时间：2026-07-13 21:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z73xrdcr

试图翻译官方题解。

首先贪心地求出最大值 $M$，显然应该是一段长度为 $k$ 的后缀变为 OR，也可以从高位到低位考虑也是同理。接下来就是要计数通过操作使得结果等于 $M$ 的方案数。

---

接下来考虑从后往前枚举，设计一个标记 $f$，$f_i = 1$ 代表任意 $x$ 从枚举到的位置往后操作第 $i$ 位一定能变为 $M$ 的第 $i$ 位，$f_i = 0$ 则表示任意 $x$ 操作到末尾均不改变。

细想一下，$\rm{AND}~1$ 和 $\rm{OR}~0$ 操作对 $x$ 无影响，$\rm{AND}~0$ 可以使 $x$ 变 $0$，$\rm{OR}~1$ 可以使 $x$ 变 $1$，则 $f_i = 1$ 一定是出现了后两种情况。

考虑当前从后往前枚举到第 $j$ 位，此时标记情况为 $f$，考虑第 $i$ 位。

若 $f_i = 1$：忽略。\
若 $f_i = 0$：（以下下标均指二进制对应位）
* 若 $M_i = 0$：
    * 若 $A_{j, i} = 0$：两种选择，选 $\rm OR$ 但 $f_i$ 仍等于 $0$，选 $\rm AND$ 使 $f_i = 1$。
    * 若 $A_{j, i} = 1$：只能选 $\rm AND$。选 $\rm OR$ 则最后 $X_i = 1$。
* 若 $M_i = 1$：
    * 若 $A_{j, i} = 0$：只能选 $\rm OR$。
    * 若 $A_{j, i} = 1$：两种选择，选 $\rm OR$ 使 $f_i = 1$，选 $\rm AND$ 但 $f_i$ 仍等于 $0$。

则可以看出，当存在 $M_i \ne A_{j, i}$ 时，只有一种选择。而当所有 $M_i = A_{j, i}$ 时，才会出现多种选择。

观察到，设 $o$ 为 $A$ 序列所有数的异或和，$f$ 满足 $f~\rm{AND}~o =o$ 时，不用再继续枚举，可以直接计算。

那我们考虑，当所有 $f_i = 0$ 的位都满足 $M_i = A_{j, i}$ 时，我们才有两种选择，且选择完后要么 $M_i = 0$ 的所有位被标记（$f_i = 1$），要么 $M_i = 1$ 的所有位被标记。标记完剩下的 $f_i = 0$ 的位的 $M_i$ 均相同。

若 $M_i = 0$ 的位留下来了，继续操作有两种情况：

1. 只能选 $\rm AND$ 或 $\rm OR$。
2. 两种情况都能选，一种情况 $f$ 不用再继续枚举，一种情况 $f$ 不变。

综上，枚举 $j$ 到任意位置时，$f$ 的值不超过两个。则枚举 $f$ 的复杂度为 $O(n)$。

---

用类似 BFS 的模拟出 $f$。当 $f$ 不用继续枚举时。统计现在还能用的 $\rm OR$ 数量 $c$ 和还未确定的操作个数（一段前缀的操作未确定）$k$，则其贡献为 $\displaystyle\sum_{i = 0}^c \binom k i$。注意到一步一步枚举 $f$ 时 $k, c$ 每次都会减不超过 $1$，考虑递推出组合数值。

定义 $f(k, c) = \displaystyle\sum_{i = 0}^c \binom k i$。发现 $f(k, c) = \displaystyle \sum_{i = 0}^c \binom {k-1} i+\binom {k-1}{i-1} = 2f(k-1, c-1)+\binom {k-1}c = 2f(k-1, c)-\binom {k-1}c$，直接在 BFS 模拟 $f$ 的时候递推即可。

注意当枚举到 $j = 0$ 时，判断 $f~\rm{AND}~M$ 是否等于 $M$，若其为 $M$ 答案加 $1$。

```c++
#include<bits/stdc++.h>
#define int long long
#define mod 998244353
using namespace std;
const int N = 2e5+5, inv2 = (mod+1)/2;
int T, n, k, a[N], fac[N], inv[N];
int qpow(int a, int b){
	int rs = 1;
	while(b){
		if(b&1) rs = rs*a%mod;
		a = a*a%mod;
		b >>= 1;
	} return rs;
}
int c(int a, int b){
	if(a < 0 || b < 0 || a < b) return 0;
	return fac[a]*inv[b]%mod*inv[a-b]%mod;
}
struct node{ int i, f, ocnt, s; };
queue<node> q;
signed main(){
	n = 200000;
	fac[0] = 1;
	for(int i = 1; i <= n; i++) fac[i] = fac[i-1]*i%mod;
	inv[n] = qpow(fac[n], mod-2);
	for(int i = n-1; i >= 0; i--) inv[i] = inv[i+1]*(i+1)%mod; 
	cin >> T;
	while(T--){
		cin >> n >> k;
		int m = 0, o = 0; 
		for(int i = 1; i <= n; i++){
			cin >> a[i]; o |= a[i];
			if(n-k+1 <= i) m |= a[i]; 
		}
		while(!q.empty()) q.pop();
		int tmp = 0;
		for(int i = 0; i <= k; i++) (tmp += c(n, i)) %= mod;
		tmp %= mod;
		q.push({n, 0, 0, tmp});
		int ans = 0;
		while(!q.empty()){
			int j = q.front().i;
			int f = q.front().f;
			int oc = q.front().ocnt;
			int s = q.front().s;
			q.pop();
			if((f&o) == o || j == 0){
				if(j == 0){
					if((f&m) == m) ans++;
					continue; 
				}
				ans += s;
				ans %= mod;
				continue;
			}
			int flg = 0;
			for(int i = 0; i < 60; i++){
				if(f&(1ll<<i)) continue;
				if(m&(1ll<<i)){
					if(!(a[j]&(1ll<<i))){
						if(flg == 0 || flg == 2) flg = 2;
						else{
							flg = 3;
							break;
						} 
					}
				} else{
					if(a[j]&(1ll<<i)){
						if(flg == 0 || flg == 1) flg = 1;
						else{
							flg = 3;
							break; 
						}
					}
				}
			}
			if(flg == 3) continue;
			auto AND = [&](){
				int tof = f;
				for(int i = 0; i < 60; i++) if(!(tof&(1ll<<i))){
					if(!(m&(1ll<<i)) && !(a[j]&(1ll<<i))) tof |= (1ll<<i);
				}
				return tof;
			};
			auto OR = [&](){
				int tof = f;
				for(int i = 0; i < 60; i++) if(!(tof&(1ll<<i))){
					if((m&(1ll<<i)) && (a[j]&(1ll<<i))) tof |= (1ll<<i);
				}
				return tof;
			};
			if(flg == 0){
				q.push({j-1, AND(), oc, (s+c(j-1, k-oc))%mod*inv2%mod});
				if(oc+1 <= k) q.push({j-1, OR(), oc+1, (s-c(j-1, k-oc))%mod*inv2%mod});	
			} else if(flg == 1){
				q.push({j-1, AND(), oc, (s+c(j-1, k-oc))%mod*inv2%mod});
			} else if(oc+1 <= k) q.push({j-1, OR(), oc+1, (s-c(j-1, k-oc))%mod*inv2%mod}); 
		}
		cout << (ans%mod+mod)%mod << '\n';
	}
	return 0;
}
```

---

### 题解 13：AND/OR

- 作者：jr_zch（UID 772999）
- 发布时间：2026-07-13 20:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1yqpmzok

## [$\text{AND/OR}$](https://atcoder.jp/contests/arc224/tasks/arc224_f)

对于单独一位来看，在使用按位或的次数最少的情况下要保留下来的策略：在其最后一次出现时进行一次或，并且后续一直或。

那么对于每一位，我们可以得知它想要保留下来最少要用多少次或，这个次数若超过 $k$，则一定不行。

那么对于所有最少或次数不超过 $k$ 个的位，直接把最后 $k$ 个数或起来就能都保留下来。

即 $m=\bigcup_{i=n-k+1}^n a_i$。

接下来考虑计数，$\text{DP}$ 是显然不好做了，肯定要往组合方向思考。

**倒着考虑每一个数的选择**，若当前数 $a_i$ 不是 $m$ 的超集，那么必须选择或，同时 $m$ 中被 $a_i$ 包含的那些位在后续就不用管了，可以直接去掉。

若当前数是 $m$ 的超集，就既可以选择或，也可以选择与。

- 如果选择与，就啥都不变继续做。

- 如果选择或，则更靠前的数都可以乱选，若当前还剩 $cnt$ 次或可以用，那么贡献的方案数即为 $\sum_{j=0}^{cnt-1} \binom {i-1}{j}$，注意当前位也要用一次或。

这里直接暴力的时间复杂度是 $O(n^2)$。

但是注意到贡献是组合数某一行的前缀和，众所周知这个东西在行数或列数 $\pm 1$ 时可以 $O(1)$ 修改，于是不难优化到 $O(n)$。

### [$\text{Code}$](https://atcoder.jp/contests/arc224/submissions/77457936)

---

