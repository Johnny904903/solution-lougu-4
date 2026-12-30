# AT_arc189_a [ARC189A] Reversi 2

- 难度：提高+/省选−（difficulty=4）
- 标签：组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc189_a

## 题目描述

在一个由 $N$ 个格子组成的棋盘上，每个格子从 $1$ 到 $N$ 进行编号。

起初，第 $i$ 个格子上写有 $i \bmod 2$ 的数字。你可以进行以下操作若干次（可以是零次）：

- 选择两个满足条件的格子 $l$ 和 $r$（要求 $l + 1 < r$），将中间格子 $l + 1, l + 2, \dots, r - 1$ 上的数字全部改为格子 $l$ 上的数字。
  - 条件是格子 $l$ 和格子 $r$ 上的数字相同。
  - 并且中间的每个格子 $i$ （$l < i < r$）上的数字要与格子 $l$ 上的不同。
  
计算最后能使每个格子 $i$ 上的数字为 $A_i$ 的操作序列数量，并对结果取 $998244353$ 的余数。

注：若两个操作序列满足以下任一条件即视作不同：长度不同，或者存在一个正整数 $t$，使得操作中第 $t$ 次选择的 $(l, r)$ 组合不同。

## 输入格式

从标准输入读入以下格式的数据：
> $N$ $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

输出计算结果。

## 样例

### 样例输入 #1

```text
6
1 1 1 1 1 0
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
10
1 1 1 1 1 0 1 1 1 0
```

### 样例输出 #2

```text
9
```

## 提示

- $1 \le N \le 2 \times 10^5$
- $0 \le A_i \le 1$
  
### 样例解释 1

为了使格子 $i(1 \le i \le N)$ 上的数字变为 $A_i$，可以按照以下步骤进行操作（这里用数列 $X = (X_1, X_2, \dots, X_N)$ 表示格子的状态）：
- 初始状态：$X = (1, 0, 1, 0, 1, 0)$。
- 选择格子 $2$ 和 $4$，之后状态变为 $X = (1, 0, 0, 0, 1, 0)$。
- 选择格子 $1$ 和 $5$，最终状态为 $X = (1, 1, 1, 1, 1, 0)$。

除了上述方法外，还有另外两种操作方法可以实现每个格子 $i$ 上的数字变为 $A_i$，因此答案是 $3$。

 **本翻译由 AI 自动生成**

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：Cx114514（UID 661641）
- 发布时间：2024-12-09 07:44
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/c4u70uhr

### 题目链接：[[ARC189A] Reversi 2](https://www.luogu.com.cn/problem/AT_arc189_a)

首先考虑这个操作，无论怎么变，一个极长同色连续段的长度永远是奇数，且极长同色连续段的两边颜色一定和原来相同。

不满足上述条件的就是无解，输出 $0$ 即可，这样剩下的序列就一定是若干个长度为奇数的极长连续段。

考虑怎么把一个 $1010\cdots0101$ 变为 $1111\cdots1111$。（$0101\cdots1010$ 变为 $0000\cdots 0000$ 是等价的）

如果把原序列中的一个 $010$ 合并，这段就会变为 $000$，在后续操作中与 $0$ 等价；如果把原序列中的一个 $101$ 合并，这段就会变为 $111$，在后续操作中与 $1$ 等价。

这也就意味着，对于一个长度为 $n$ 的 $1010\cdots0101$ 进行一次操作，就转化为了长度为 $n-2$ 的 $1010\cdots 0101$，而这样的操作有 $n-2$ 种。

令 $f_i$ 表示把一个长度为 $i$ 的 $1010\cdots0101$ 变为 $1111\cdots1111$ 的方案数。

则易得转移：

$f_i=f_{i-2} \times \left(i-2\right)$

这样我们就求得了每个连续段的操作方案数。

令极长连续段个数为 $m$，每一段的长度为 $len$。

首先钦定每一个连续段中使用的是哪一种操作，这样有 $\prod\limits_{i=1}^{m} f_{len_i}$ 种。

再考虑每一步操作的先后顺序。

每一个连续段需要操作 $\left \lfloor 
\frac{len_i}{2}  \right \rfloor$ 次，一共需要操作 $\sum\limits_{i=1}^{m}\left \lfloor 
\frac{len_i}{2}  \right \rfloor$ 次。可以看作每一个连续段在操作序列中选一些位置。

令 $k=\sum\limits_{i=1}^{m}\left \lfloor 
\frac{len_i}{2}  \right \rfloor$。

第 $1$ 个连续段选择的方案数有 $\binom{k}{\left \lfloor 
\frac{len_1}{2}  \right \rfloor}$，在第 $2$ 段选择的时候，第 $1$ 段选择的位置已经不能再选了，故方案数为 $\binom{k-\left \lfloor 
\frac{len_2}{2}  \right \rfloor}{\left \lfloor 
\frac{len_1}{2}  \right \rfloor}$。以此类推，总方案数为 $\prod\limits_{i=1}^m\binom{k-\sum\limits_{j=1}^{i-1}\left \lfloor 
\frac{len_j}{2}  \right \rfloor}{\left \lfloor 
\frac{len_i}{2}  \right \rfloor}$。

答案为：

$$\prod\limits_{i=1}^{m} f_{len_i}\times\prod\limits_{i=1}^m\binom{k-\sum\limits_{j=1}^{i-1}\left \lfloor 
\frac{len_j}{2}  \right \rfloor}{\left \lfloor 
\frac{len_i}{2}  \right \rfloor}$$

---

### 题解 2：Solution Of AT_arc189_a [ARC189A] Reversi 2 魔怔。

- 作者：Dr1fty（UID 729358）
- 发布时间：2024-12-09 13:12
- 点赞：20
- 原文链接：https://www.luogu.com.cn/article/rib8jjad

你是一位刚刚打完 NOIP 的魔怔 OIer。

面对自己挂的惨不忍睹的分数，你决定打一下 unr 的 ARC 发泄一下。

打开了 T1，发现是一道神秘的计数问题，跟之前的 NOIP T2 都是【数据删除】的数数题。

于是你就开始数了，你先从全是 $1$ 的序列开始考虑，你发现对于一个长度为 $n$ 的全是 $1$ 的序列，如果 $n$ 为偶数，那么显然这是无解的，而当 $n$ 是奇数的时候，你会发现它的方案数实际上就是 [A001147](https://oeis.org/A001147)。具体地，你计一个 $f_{i}$ 代表长度为 $2i + 1$ 的序列的方案数，你容易发现，对于每一种 $f_{i - 1}$ 都可以从左右两边转移（除了中间的两个 $0$ 消掉变成 $1$ 的那种），那么就有递推式 $f_{i} = f_{i - 1} \times (2i - 1)$，这样我们就迈出了第一步。

然后你又会发现这个问题，由于各个连续相等的子段互相不关联，那么就等价于在保证局部有序的情况下乱排的个数，然后你就觉得太麻烦了，于是乱交了几发就下播睡觉了。

在睡梦中，你发现我们如果记这些连续相等的子段的长度为 $(l_1, l_2, \ldots, l_m)$，那么由于每一个长度为 $l_i$ 的序列必须且只能通过 $\lfloor \frac{l_i}{2} \rfloor$ 次操作解决，那么这个问题就变成了一个 [多重集的排列数](https://oi-wiki.org/math/combinatorics/combination/#%E5%A4%9A%E9%87%8D%E9%9B%86%E7%9A%84%E6%8E%92%E5%88%97%E6%95%B0--%E5%A4%9A%E9%87%8D%E7%BB%84%E5%90%88%E6%95%B0) 的问题，当然，这里的 $n_i=\lfloor \frac{l_i}{2} \rfloor$，又由于每一个子序列都有 $f_{\lfloor \frac{l_i}{2} \rfloor}$ 种方案，那么我们再把答案乘上 $\prod_{i = 1}^{n} f_{\lfloor \frac{l_i}{2} \rfloor}$，秒掉了。

第二天起来，你生气地敲着你的代码，看来不仅 NOIP 没有 RP，ARC 也没有 RP，你的人生也没有 RP 啊。越练越菜啊。没有天赋啊。

在胡思乱想中，终于，你敲出了一份正确的 [代码](https://atcoder.jp/contests/arc189/submissions/60603260)。

---

### 题解 3：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：Cookie_King（UID 1065171）
- 发布时间：2026-11-08 15:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ghl8zx6y

题外：校内模拟赛打这个题糖丸了，没处理 $n=1$ 的情况，还没处理最后一段同色段，导致 $100 \to 0$。

## Solution
首先由题目得，当 $a_1$ 和 $a_n$ 不是初始值时无解，输出 $0$。

定义一个**极大同色段**为目标序列中一段连续相同的数，并且无法再向左或向右扩展。

显然，只要有一个极大同色段的长度是偶数，就不可能实现，输出 $0$。

然后题目中这个操作可以看成是把一个不在两边的极大同色段的值反转，然后和两侧的极大同色段合并。因为一个极大同色段内部对合并没有影响，所以可以看成一个值。

然后我们来看一下每种序列变成一个极大同色段有多少种操作**方案**数：

对于 $\texttt 101$：反转 $\texttt 0$，有 $1$ 种操作方案；

对于 $\texttt 10101$：依次反转两个 $\texttt 0$，有 $2$ 种；或者先把中间的 $\texttt 1$ 反转成 $\texttt 0$，再把中间三个 $\texttt 0$ 反转成 $\texttt 1$，一共有 $3$ 种；

对于 $\texttt 1010101$：现在序列变长了，好像不能再枚举答案了。这时我们发现：只要从中间选一个数反转，忽略极大同色段之后就变成了上一种情况，而上一种情况的方案数我们是知道的！这就意味着我们可以通过递推获取所有长度的答案。选择第一个数的方案数有 $5$ 种，所以现在的方案数共有 $5 \times 3 = 15$ 种。

综上所述，可以列出转移方程：设 $dp_i$ 表示长度为 $i$ 的序列全部合并的方案数，则有 $dp_i = dp_{i-2} \times (i - 2)$。

当 $i = 1$ 时，未避免讨论，规定 $dp_1 = 1$ 表示长度为 $1$ 的序列合法。经验证，发现 $dp_3 = dp_1 \times (3 - 1)$。

现在知道了方案数，但对于一个序列还有不同的**操作步骤**数。因为不同的极大同色段的步骤可以相互交错，但是同一个段内部的步骤必须依次给出。

这就好像是有一排气球，对于每列气球都只能先射底部的气球，问有多少种方案可以射完全部气球。（思路由 @[_Largestbug](/user/1395505) [提供](/problem/U716795)。）如果不考虑每一列的限制，一共有 $sum!$ 种；但是我们需要去掉每一列的全排列，所以共有 $\frac {sum!}{\prod_{i=1}^{n} (a_i !)}$ 种。

那么对于一个有 $n$（$n$ 是奇数）个极大同色段的序列，每次操作会把三个同色段合并为一个，而目标是只剩下一个极大同色段，所以操作步骤数为 $\lfloor \frac{n}{2} \rfloor$。然后就是上面的处理方法，注意除法取模要用逆元。

## Code
[AC 记录](https://atcoder.jp/contests/arc189/submissions/80706100)

```cpp
#include<iostream>
#include<cstdio>
#define ll long long
using namespace std;
const ll N=200002,MOD=998244353;
int n,a[N],fac=1,inv[N];
ll dp[N],vt[N],sum=0,tot=0,ans=1;
inline ll mo(ll x){return x-x/MOD*MOD;}
inline ll fpow(ll a,ll b){ll ret=1;for(;b;b>>=1){if(b&1)ret=mo(ret*a);a=mo(a*a);}return ret;}
int main(){
	scanf("%d",&n);
	ll cnt=0;
	for(int i=1;i<=n;++i){
		scanf("%d",&a[i]);
		if(i>1&&a[i]!=a[i-1]){
			if(!(cnt&1)){
				printf("0\n");
				return 0;
			}
			cnt=1;
		}
		else
			cnt++;
	}
	if(!(cnt&1)||a[n]!=(n&1)||a[1]==0){
		printf("0\n");
		return 0;
	}
	dp[1]=1;
	for(ll i=3;i<=n;i+=2)
		dp[i]=mo(dp[i-2]*(i-2));//计算方案数
	cnt=0;
	for(int i=1;i<=n;++i){
		if(i>1&&a[i]!=a[i-1]){
			if(cnt==1)
				continue;
			vt[++tot]=cnt/2,sum+=(cnt/2);//统计步骤数对答案影响
			ans=mo(ans*dp[cnt]);//先乘上不同方案数
			cnt=1;
		}
		else
			cnt++;
	}
	if(cnt>1){//一定要处理！就是这里让我挂了100分
		vt[++tot]=cnt/2,sum+=(cnt/2);
		ans=mo(ans*dp[cnt]);
	}
	for(ll i=1;i<=sum;++i)
		fac=mo(fac*i);
	inv[sum]=fpow(fac,MOD-2);
	for(ll i=sum;i;--i)//线性预处理阶乘逆元
		inv[i-1]=mo(inv[i]*i);
	ans=mo(ans*fac);
	for(int i=1;i<=tot;++i)
		ans=mo(ans*inv[vt[i]]);//去掉每个极大同色段操作步骤不同排列的影响
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 4：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：Fagio（UID 1395911）
- 发布时间：2026-11-18 16:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9far69yq

一个全 0 或全 1 的段一定是在内部更短的全 0 全 1 段操作变成这样，而不可能是更长的全 0 全 1 段操作变成的。

所以对每一个全 0 全 1 段考虑：

长为 $s$，一定是由长为 $s-2$ 的连续段操作一次成的，而这个长为 $s-2$ 的连续段有 $s-2$ 种位置。

所以长为 $s$ 的段的操作方案数 $p_s$ 就是 $p_{s-2}\times(s-2)$，也就是 $(s-2)!!$，可以预处理。

- $a!!$ 代表**双阶乘**，指不超过该数，且与其奇偶性相同的所有正整数的乘积，例如 $7!! = 7 × 5 × 3 × 1 = 105$。

那么这些全 0 全 1 内部的方案数搞定了，怎么合起来呢？

每个全 0 全 1 其实是互不干扰的，随便操作 $\lfloor\frac{len}{2}\rfloor$ 次，但是内部有顺序限制，所以是 $\frac{(\sum\lfloor\frac{len}{2}\rfloor)!}{\prod(\lfloor\frac{len}{2}\rfloor!)}$ 次。

所以最终答案是：

$$
\large\prod((len-2)!!)\frac{(\sum\lfloor\frac{len}{2}\rfloor)!}{\prod(\lfloor\frac{len}{2}\rfloor!)}
$$

最后有一些特判，就是偶数长的连续段或者是 $a_1$ 不是 1 的话都没有可能的方案，输出 0。

代码：

```c++
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
int qpow(int x,int n=mod-2){
	int ans=1;
	while(n){
		if(n&1)(ans*=x)%=mod;
		(x*=x)%=mod;
		n>>=1;
	}
	return ans;
}
int n,p[200005],fac[200005],inv[200005],len,a[200005],s,ans=1;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	inv[0]=fac[0]=p[1]=1;
	for(int i=1;i<=n;i++){
		if((i&1)&&i>1)p[i]=(p[i-2]*(i-2))%mod;
		fac[i]=(fac[i-1]*i)%mod;
		inv[i]=qpow(fac[i]);
		cin>>a[i];
		if(a[i]!=a[i-1]&&i>1){
			if(!(len&1)){
				cout<<0;
				return 0;
			}
			s+=len/2;
			(ans*=inv[len/2]*p[len]%mod)%=mod;
			len=0;
		}
		len++;
	}
	if(a[1]!=1){
		cout<<0;
		return 0;
	}
	if(!(len&1)){
		cout<<0;
		return 0;
	}
	s+=len/2;
	(ans*=inv[len/2]*p[len]%mod)%=mod;
	cout<<ans*fac[s]%mod;
	return 0;
}
```

---

### 题解 5：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：E_fang（UID 1386739）
- 发布时间：2025-07-08 22:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/v7k9xs27

# arc189_a Reversi 2

## 简要题意

给定一个序列 $b$，初始时 $b_i=i\bmod 2$。

输入一个序列 $a$，$a_i\in \{0,1\}$。

可以进行任意次如下操作：

- 选定 $l,r(r-l>1)$，对每一个 $i\in [l+1,r-1]$，执行 $a_i\leftarrow a_l$。

当然，执行是有条件的，得满足 $a_l=a_r$，且 $\forall i\in [l+1,r-1]，a_i\neq a_l$。

问有多少种不同的操作序列能使得 $b$ 变换为 $a$。

## 题解

知识点：排列组合。

启发：

- 多重集排列数

典型的 ARC style 题目，小巧精妙，适合静下心仔细推敲。

看着没什么思路，不妨找点性质。

选定的 $l,r$，要求 $a_l=a_r$，操作前还需要满足 $\forall i\in [l+1,r-1]，a_i\neq a_l$，操作是将 $a_{l+1}\sim a_{r-1}$ 赋值为 $a_l$，所以这个操作可以看作给 $a_{l+1}\sim a_{r-1}$ 取反。

当一个 $i$ 被之前的操作成功取反后，$i$ 在之后将无法作为一个 $l$ 或者 $r$ 参与操作，因为肯定有 $a_{i-1}=a_i=a_{i+1}$。

当一个 $i$ 作为 $l$ 后，将不可能再作为 $l$。

同理，当一个 $i$ 作为 $r$ 后，也不可能再作为 $r$。

考虑对 $a$ 每一个颜色段（连续的 `0` 或者 `1`）求解，相邻颜色段间是独立的，原因是操作的 $l,r$ 应该满足 $a_l=a_r$。

每一个段的长度一定是**奇数**，不然无解，因为此时 $b$ 的左端点和右端点不同，无法操作成同色。

长度为 $1$ 的段对答案无贡献，无法进行操作，不过不能忽略，因为要判无解。

考虑什么时候无解，对于段 $[l,r]$，以下情况会导致无解：

- $a_l\neq a_r$

- $a_l\neq l\bmod 2$

- $a_r\neq r\bmod 2$

可以发现上面的条件已经顺便把 $r-l+1$ 为奇数判了。

现在考虑每个颜色段的贡献计算，目的是将 `01` 交替的段转化为全为 `0` 或者 `1` 的段，由于两种情况通过置换后完全等价，只考虑将 `1` 开头并 `01` 交替的段转化为全为 `1` 的段。

设一个 `01` 交替段长度为 $len$。

初始时共有 $len-2$ 对 $(l,r)$ 可进行操作，每次操作后，对数都会减少 $2$，直到减少到 $1$，此时再操作，便成为了全 `1` 的段，故不管怎么操作，操作次数都为 $\lfloor \frac{len-2}{2} \rfloor +1=\frac{len-1}{2}$ 次。

准备进行第 $i$ 次操作时，有 $len-2-2(i-1)=len-2i$ 对可选的 $(l,r)$ 操作，故操作方案数为 $\displaystyle \prod_{i=1}^\frac{len-1}{2} (len-2i)=\prod_{i=1}^{\frac{len-1}{2}} (2i-1)$。

接下来考虑段之间贡献的合并。

除了简单地将各自的操作方案数相乘，还得考虑到操作可以交替进行，段之间的操作存在顺序，段内的顺序已经被前面考虑，所以要用到多重集的排列数，设有 $k$ 个段，第 $i$ 个段有 $s_i$ 次操作，设 $\displaystyle N=\sum_{i=1}^k{s_i}$，则排列数为：

$$\displaystyle \frac{N!}{\prod_{i=1}^k s_i!}$$

设段长为 $l_i$，那么总的答案就是：

$$\large \displaystyle \frac{(\sum_{i=1}^k \frac{l_i-1}{2})!}{\prod_{i=1}^k (\frac{l_i-1}{2})!} \times \prod_{j=1}^k \prod_{i=1}^{\frac{l_j-1}{2}} (2i-1)$$

```cpp
#include<bits/stdc++.h>
using namespace std;

#define rep(i,l,r) for(int i=(l);i<=(r);++i)
#define per(i,l,r) for(int i=(r);i>=(l);--i)
#define pr pair<int,int>
#define fi first
#define se second
#define pb push_back
#define all(x) (x).begin(),(x).end()
#define sz(x) (int)(x).size()
#define bg(x) (x).begin()
#define ed(x) (x).end()

#define N 202507
#define int long long

const int mod=998244353;
int n,a[N],fac[N],cnt[N];

inline int inv(int a){
    int b=mod-2,ans=1;

    while(b){
        if(b&1){
            ans=ans*a%mod;
        }
        a=a*a%mod;
        b>>=1;
    }

    return ans;
}

signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);

    cin>>n;

    fac[0]=1;

    rep(i,1,n){
        cin>>a[i];
        fac[i]=fac[i-1]*i%mod;
    }

    {
        cnt[3]=1;
        int st=5;

        while(st<=n){
            cnt[st]=cnt[st-2]*(st-2)%mod;
            st+=2;
        }
    }

    vector<pr>v;

    int sum=0;

    int ls=1;
    rep(i,1,n){
        if(a[i]!=a[ls]){
            int l=ls,r=i-1;
            sum+=(r-l)/2;

            v.pb({ls,i-1});
            ls=i;
        }
    }

    v.pb({ls,n});
    sum+=(n-ls)/2;

    int ans=fac[sum];

    for(pr u:v){
        int l=u.fi,r=u.se;

        if(a[l]!=a[r]||a[l]!=l%2||a[r]!=r%2){
            cout<<0;
            return 0;
        }

        if(l==r){
            continue;
        }

        ans=ans*inv(fac[(r-l)/2])%mod;
        ans=ans*cnt[r-l+1]%mod;
    }

    cout<<ans;

    return 0;
}
```

---

### 题解 6：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：MspAInt（UID 736801）
- 发布时间：2024-12-11 16:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y82j6hb8

我重生了，重生在吃掉山椒味香脆笋的前一分钟，我忽然意识到做题比吃山椒味香脆笋更重要，于是我放下山椒味香脆笋打开 kenkoooo。

---

首先发现连续段互不影响，于是单独考虑。

连续段的两端 $l,r$ 要满足 $A_l=l\bmod2,A_r=r\bmod2$，如果不满足说明被修改过，则相邻一定还有和它一样的，与其是边界矛盾。现在判断完 0 方案。

然后一段的方案数是什么？设 $f_i$ 表示一个长度为 $i$ 的全 0/1 段的方案数。考虑现在是 01010…… 的形式，把 101 变成 111，然后串变成 01110，发现此后等价于对 010 的操作。可知 $f_i=(i-2)f_{i-2}$。每一段方案数乘起来。

再说操作顺序。相当于每一段的操作混起来，但段内操作不能乱。每一段乘上 $(\lfloor\frac{i}{2}\rfloor!)^{-1}$，再乘上 $(\sum {\lfloor\frac{i}{2}\rfloor})!$。

Code:

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;

const int N=2e5+10,mod=998244353;
int n,f[N],len,a[N],ans=1,fct[N],sum;

int qpow(int x,int y){
    int ret=1;
    while(y){
        if(y&1)ret=1ll*ret*x%mod;
        y>>=1;x=1ll*x*x%mod;
    }
    return ret;
}

signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    scanf("%d",&n);f[1]=fct[0]=1;
    for(int i=3;i<=n;i+=2)f[i]=(i-2ll)*f[i-2]%mod;
    for(int i=1;i<=n;i++)fct[i]=1ll*i*fct[i-1]%mod,scanf("%d",&a[i]);
    if(!a[1])return puts("0"),0;
    a[0]=a[n+1]=-1;len=1;
    for(int i=2;i<=n+1;i++){
        if(i<=n&&(a[i]!=a[i-1]||a[i]!=a[i+1])&&a[i]!=(i&1)){ans=0;break;}
        if(a[i]!=a[i-1])ans=1ll*ans*f[len]%mod,ans=1ll*ans*qpow(fct[len/2],mod-2)%mod,sum+=len/2,len=0;
        len++;
    }
    ans=1ll*ans*fct[sum]%mod;
    printf("%d\n",ans);
    return 0;
}
```

---

### 题解 7：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：ybc2027_sutongyan（UID 948757）
- 发布时间：2026-11-18 14:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ejf39h19

### 思路
下面说的连续段都是指极大的颜色相同的区间，比如序列 $10011110$ 的连续段就是 $[1,1],[2,3],[4,7],[8,8]$。

首先很容易发现两端的格子是无法改变颜色的，因此如果 $A_1$ 和 $A_n$ 与自己下标的奇偶不同方案数肯定是 0。

通过自己手动模拟一下最开始 01 序列的变化可以发现无论是 1 还是 0 的连续段长度都是奇数。这个很好理解，因为想要把一段变成同一种颜色，最开始一定是 $010\to000$ 或者 $101\to111$。接着连续段的长度只会不变或在两端同时增加。

可以发现，经过操作，连续段的数量是越来越少的。也就是说，若对区间 $[L,R]$ 进行了操作过后，想要再次改动这个区间内的元素，必须对一个更大的包含其的区间操作。

因此同一个操作一定只影响一个连续段，不可能跨越不同连续段。

可以对每一个连续段单独考虑，可以用一个 dp 处理出长度为 $i$ 的连续段变成全部同色的不同操作序列数，有转移式子：
$$
dp_i=(i-2)\cdot dp_{i-2}
$$
不同段之间也可以操作的先后顺序，但是这个顺序**不是简单的整块先后**，也可以先对连续段 $A$ 操作一半，就去操作其它连续段了，最后再来操作 $A$。

容易发现，虽然方案不同，但是所有操作序列的操作步数都是一样的。

设 $past$ 表示前面总共用的操作次数，$now$ 表示现在连续段需要的操作次数。那么答案还需要乘上每一步之间的排列：
$$
\binom{now+past}{now}
$$
### code
```cpp
#include<bits/stdc++.h>
#define int long long
//#define lc p<<1
//#define rc p<<1|1
#define endl putchar('\n')
#define psp putchar(' ')
using namespace std;
typedef unsigned long long ull;
typedef long long ll;
const int N=2e5+5;
const int mod=998244353;
int read(){
	int x=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9')x=(x<<3)+(x<<1)+c-'0',c=getchar();
	return x*f;
}
void print(int x){
	if(x<0)putchar('-'),x=-x;
	if(x<10){putchar(x+'0');return;}
	print(x/10);
	putchar(x%10+'0');
}
void putstr(string s){
	for(int i=0;i<s.size();i++)putchar(s[i]);
}
int lowbit(int x){
	return x&-x;
}
int n,m,k;
int T;
int a[N];
int cnt[N];
int dp[N];
int fac[N];
int inv[N];
int poww(int a,int b){
	int res=1;
	while(b){
		if(b&1)res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
int C(int n,int m){
	return fac[n]*inv[n-m]%mod*inv[m]%mod;
}
signed main(){
	//ios::sync_with_stdio(0);
	n=read();
	for(int i=1;i<=n;i++)a[i]=read();
	fac[0]=1;
	for(int i=1;i<=n;i++)fac[i]=fac[i-1]*i%mod;
	inv[n]=poww(fac[n],mod-2);
	for(int i=n-1;i>=0;i--)inv[i]=inv[i+1]*(i+1)%mod;
	if(a[1]!=1||a[n]!=n%2){
		print(0);
		return 0;
	}
	int i=1;
	dp[3]=1;
	dp[1]=1;
	for(int i=5;i<=n;i++){
		dp[i]=((i-2)*dp[i-2])%mod;
	}
	int tot=1;
	int pai=0;
	while(i<=n){
		int j=i;
		while(j+1<=n&&a[j+1]==a[i])j++;
		if((j-i+1)%2==0){
			print(0);
			return 0;
		}
		if((j-i+1)<3){
			i=j+1;
			continue;
		}
		int nowpai=(j-i+1)/2;
		int mul=C(nowpai+pai,nowpai);
//		print(max(nowpai,pai)+1),psp,print(min(nowpai,pai)),psp,print(A(max(nowpai,pai)+1,min(nowpai,pai))),endl;
		tot*=mul*dp[j-i+1]%mod;
		tot%=mod;
		pai+=(j-i+1)/2;
		i=j+1;
	}
	print(tot%mod);
}

```

---

### 题解 8：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：gcx114514（UID 575275）
- 发布时间：2025-06-06 09:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l7mslzn5

有点意思。

首先发现每个极长相同段互相不影响，那么方案数是他们独立的方案数相乘，再乘上他们操作之间的多重集排列数。

考虑一个长度为 $i$ 的极长序列有多少种方案，注意到长度 $i$ 一定是奇数。每次可以选择一个长度为 $3$ 的区间将其推平，发现若干将连续相同的东西看作一个，那么该长度为 $i$ 的区间变成了一个长度 $i-1$ 的区间。这样一次操作有 $i-2$ 种选择。

那么设 $f_i$ 表示长度为 $i$ 序列的操作方案数，那么有：
$$
f_i=(i-2)f_{i-2}
$$

边界条件 $f_1=1$。

根据上述操作，发现长度为 $i$ 的序列每次相当于长度减少 $2$，所以操作次数为 $\frac{i-1}{2}$ 的，然后不同序列之间排列一下即可。

时间复杂度：$O(n)$。

### Code
```cpp
#include <bits/stdc++.h>
#define pii pair<int,int>
#define pb emplace_back
#define ll long long
#define mk make_pair
#define se second
#define fi first
//#define mid ((l+r)>>1)
//#define rs now<<1|1
//#define ls now<<1
using namespace std;
bool Mst;
const int Max=2e5+10;
const int mod=998244353;
const int inf=1e9+10;

inline int read(){
   int res=0,v=1;
   char c=getchar();
   while(c<'0'||c>'9'){v=(c=='-'?-1:1);c=getchar();}
   while(c>='0'&&c<='9'){res=(res<<3)+(res<<1)+(c^48);c=getchar();}
   return res*v;
}

template <int mod>
struct modint{

    int val;

    static int norm(const int &x){return x<0?x+mod:x;}
    static int Norm(const int &x){return x>=mod?x%mod:x;}

    modint inv()const{
        int a=val,b=mod,u=1,v=0,t;
        while(b>0)t=a/b,swap(a-=t*b,b),swap(u-=t*v,v);
        return modint(u);
    }


    modint():val(0){}
    modint(const int &m):val(norm(m)){}
    modint(const long long &m):val(norm(m%mod)){}
    modint operator -()const{return modint(norm(-val));}
    bool operator ==(const modint &x){return val==x.val;}
    bool operator !=(const modint &x){return val!=x.val;}
    bool operator <=(const modint &x){return val<=x.val;}
    bool operator >=(const modint &x){return val>=x.val;}
    bool operator >(const modint &x){return val>x.val;}
    bool operator <(const modint &x){return val<x.val;}
    modint& operator *=(const modint &x){return val=static_cast<int>(1ll*val*x.val%mod),*this;}
    modint& operator <<=(const modint &x){return val=(1ll*val<<x.val)%mod,*this;}
    modint& operator +=(const modint &x){return val=Norm(1ll*val+x.val),*this;}
    modint& operator -=(const modint &x){return val=norm(1ll*val-x.val),*this;}
    modint& operator >>=(const modint &x){return val>>=x.val,*this;}
    modint& operator ^=(const modint &x){return val^=x.val,*this;}
    modint operator >>(const modint &x){return modint(*this)>>=x;}
    modint operator <<(const modint &x){return modint(*this)<<=x;}
    modint& operator /=(const modint &x){return *this*=x.inv();}
    modint operator +(const modint &x){return modint(*this)+=x;}
    modint operator -(const modint &x){return modint(*this)-=x;}
    modint operator *(const modint &x){return modint(*this)*=x;}
    modint operator /(const modint &x){return modint(*this)/=x;}
    modint operator ^(const modint &x){return modint(*this)^=x;}
    friend std::ostream& operator<<(std::ostream& os,const modint &a){return os<<a.val;}
    friend std::istream& operator>>(std::istream& is,modint &a){return is>>a.val;}
};
typedef modint<998244353>m98;

template <int mod>
struct Math{
    typedef modint<mod>Modint;
    Modint frac[Max],inv[Max];
    Math(){
        int n=Max-1;frac[0]=inv[0]=1;for(int i=1;i<=n;++i)frac[i]=frac[i-1]*i;
        inv[n]=frac[n].inv();for(int i=n-1;i>=1;--i)inv[i]=inv[i+1]*(i+1);
    }
    Modint C(int n,int m){return(n<m||m<0||n<0)?0:frac[n]*inv[m]*inv[n-m];}
    Modint A(int n,int m){return(n<m||m<0||n<0)?0:frac[n]*inv[n-m];}
};
typedef Math<998244353>M98;

M98 P;

m98 ksm(m98 a,int b){
    m98 ans=1;
    for(;b;b>>=1){
        if(b&1)ans=ans*a;
        a=a*a;
    }
    return ans;
}
int a[Max];

m98 f[Max];

bool Med;
signed main(){
    int n=read();for(int i=1;i<=n;++i)a[i]=read();
    int len=0;m98 ans=1;int Len=0;a[0]=-1;
    f[1]=0;f[3]=1;
    for(int i=5;i<=n;i+=2){
        f[i]+=f[i-2]*(i-2);
    }
    for(int i=1;i<=n;++i){
        if(a[i]!=a[i-1]){
            if(a[i]!=i%2){cout << "0\n";return 0;}
            if(len>=3){
                // ans*=ksm(3,(len-3)/2);
                ans*=f[len];
                Len+=(len)/2;
                ans*=P.inv[(len)/2];
            }
            len=0;
        }
        ++len;
    }
    if(len>=3){
        // ans*=ksm(3,(len-3)/2);
        ans*=f[len];
        Len+=(len)/2;
        ans*=P.inv[(len)/2];
    }
    ans*=P.frac[Len];
    cout << ans << "\n";

   cerr<< "Time: "<<clock()/1000.0 << "s\n";
   cerr<< "Memory: " << (&Mst-&Med)/1000000.0 << "MB\n";
   return 0;
}
/*

*/
```

---

### 题解 9：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：鲤鱼江（UID 576467）
- 发布时间：2025-06-06 08:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bbhyk841

首先把序列划分成若干极长的全一段和全零段，发现不会有操作导致其端点不在同一极长段里。

考虑单独看一段长度为 $m$ 的全一段，构造出其方案数是多少，我们可以枚举起点，然后把连续三个并到一起，递归到 $m-2$ 的子问题，如果用 $f_i$ 表示长度为 $i$ 的段的方案数，那么 $f_i=(i-2)f_{i-2}$。

所以一段长度为 $m$ 的段需要 $\frac {m-1}2$ 次操作，共有 $f_m$ 种方案，再用多重集排列组合合并所有段的操作即可。

```cpp
#include<bits/stdc++.h>

using namespace std;

const int N=2e5+10;
const int mod=998244353;
struct modint {
    int val;
    static int norm(const int& x) { return x < 0 ? x + mod : x; }
    modint inv() const {
        int a = val, b = mod, u = 1, v = 0, t;
        while (b > 0) t = a / b, swap(a -= t * b, b), swap(u -= t * v, v);
        return modint(u);
    }
    modint() : val(0) {}
    modint(const int& m) : val(norm(m)) {}
    modint(const long long& m) : val(norm(m % mod)) {}
    modint operator-() const { return modint(norm(-val)); }
    modint& operator+=(const modint& o) { return val = (1ll * val + o.val) % mod, *this; }
    modint& operator-=(const modint& o) { return val = norm(1ll * val - o.val), *this; }
    modint& operator*=(const modint& o) { return val = static_cast<int>(1ll * val * o.val % mod), *this; }
    modint operator-(const modint& o) const { return modint(*this) -= o; }
    modint operator+(const modint& o) const { return modint(*this) += o; }
    modint operator*(const modint& o) const { return modint(*this) *= o; }
	friend std::ostream& operator<<(std::ostream& os, const modint a) { return os << a.val; }
}ans=1,f[N];
template < int Max >
struct Choose{
	modint frac[Max+10],inv[Max+10];
	Choose(){
		frac[0]=inv[0]=1;for(int i=1;i<=Max;++i) frac[i]=frac[i-1]*i;
		inv[Max]=frac[Max].inv();for(int i=Max-1;i;--i) inv[i]=inv[i+1]*(i+1);
	}
	modint* operator [](const int x){return x?frac:inv;}
	modint operator ()(const int x,const int y){return x<y||y<0?0:frac[x]*inv[y]*inv[x-y];}
};
int n,a[N],p[N],ct,cnt;
Choose < N > C;

inline modint expow(modint x,int y){modint res=1;for(;y;y>>=1,x*=x)if(y&1)res*=x;return res;}

int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n;for(int i=1;i<=n;++i) cin>>a[i];
	f[1]=1;for(int i=3;i<=n;i+=2) f[i]=f[i-2]*(i-2);
	if(!a[1]) ans=0;
	for(int i=1,j;i<=n;i=j){
		j=i;while(j<=n&&a[++j]==a[i]);
		p[++ct]=j-i;if(!((j-i)&1)) ans=0;
	}
	for(int i=1;i<=ct;++i){
		cnt+=(p[i]-1)/2;
		if(p[i]>1) ans*=f[p[i]]*C[0][(p[i]-1)/2];
	}
	ans*=C[1][cnt];cout<<ans<<'\n';
	return 0;
}
```

---

### 题解 10：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：A2_Zenith（UID 906856）
- 发布时间：2024-12-11 20:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e237plsh

好的我们来做一下这个题。

首先看到这个 $i \bmod 2$ 以及这样的一个区间修改状物，不难联想到差分数组。

那么考虑对于一次操作我们做了什么。

容易发现这个操作要满足的条件其实是差分序列上 $d_{l+1}=1$，$d_r = 1$，且 $d_{l+2}$ 到 $d_r$ 全是 $0$。

然后一次操作实质上是将 $d_{l+1}\leftarrow 0$，$d_{r} \leftarrow 0$。

容易发现操作完之后的序列一定是若干段极长的 $0/1$ 连续段交替来，由上面的结论，这些个零连续段的长度是偶数，因为我们一次消灭两个一。

那考虑我们将一个长 $2l$ 的全一序列削成全零序列的方案数 $f_l$ 。

注意到，我们的第一步操作有 $2l-1$ 中操作手段，后面是 $2l-2$ 的子问题，所以 $f_l = f_{l-1} \times (2l-1)$。

设结果序列总共有 $2x$ 个零，这些个极长零连续段的长度是 $2l_1,2l_2 \cdots 2l_k$，那么方案数是 $\dbinom{x}{l_1,l_2 \cdots l_k} \prod\limits_{i=1}^kf_{l_i}$。

做完了，时间复杂度是 $\mathcal{O}(n)$。


```cpp
#include<bits/stdc++.h>
#define int long long
#define PII pair<int,int>
#define fir first
#define sec second
#define mp make_pair
#define endl '\n'
using namespace std;
const int maxn=5e5+7;
const int mod=998244353;
int n;
int f[maxn];
int a[maxn];
vector<int> A;
int Fac[maxn];
int iFac[maxn];
inline int qpow(int a,int b){
    int ans=1;
    while(b){
        if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return ans;
}
inline void Init(){
    Fac[0]=1;
    for(int i=1;i<=n;i++)Fac[i]=Fac[i-1]*i%mod;
    iFac[n]=qpow(Fac[n],mod-2);
    for(int i=n-1;i>=0;i--)iFac[i]=iFac[i+1]*(i+1)%mod;
}
signed main(){ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    #ifndef ONLINE_JUDGE
    freopen("1.in","r",stdin);
    freopen("1.out","w",stdout);
    #endif
    cin>>n;
    Init();
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=n;i>=1;i--)a[i]^=a[i-1];
    f[1]=1;
    for(int i=2;i<=n;i++)f[i]=f[i-1]*(2*i-1)%mod;
    int l=1,r=0;
    while(l<=n){
        while(a[l]&&l<=n)++l;
        if(l>n)break;
        int r=l-1;
        while((a[r+1]==0)&&r<n)++r;
        A.push_back(r-l+1);
        if((r-l+1)&1){
            cout<<0<<endl;
            cout.flush();
            return 0;
        }
        l=r+1;
    }
    int o=0;
    for(auto l:A)o+=(l>>1);
    int ans=Fac[o];
    for(auto l:A){
        int t=iFac[l>>1]*f[l>>1]%mod;
        (ans*=t)%=mod;
    }
    cout<<ans<<endl;
    cout.flush();
    return 0;
}
```

---

### 题解 11：题解：AT_arc189_a [ARC189A] Reversi 2

- 作者：Richard_Whr（UID 525375）
- 发布时间：2024-12-11 11:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bfegnlse

将两个序列都进行下列变换：

$$a_i \leftarrow [a_i\not=a_{i-1}]$$

令 $a_1=0$。

原始操作是选一段和两侧都不相同的连续段，然后取反。

对应到现在的序列就是选两个 $1$ 变成 $0$，要求中间不能有额外的 $1$。

然后就比较简单了，注意两个序列某位置都是 $0$ 直接删去不用考虑，两个都是 $1$ 一定不能动，将整个序列切割成若干段。设每一段有 $c_i$ 个 $1$，那么我们只需要考虑每一段的方案数以及合并的方案数。

设 $f(n)$ 表示 $c_i=n$ 的答案。

第一次可以任选一个位置删掉相邻两个 $1$，由于中间不能有 $1$，方案数为 $(n-1)$，之后的方案数为 $f(n-2)$。

有递推式： $f(n)=(n-1) \times f(n-2),f(0)=1$

合并只需要考虑两段合并即可推广，其实就是两个有序序列任意归并的方案数：$\binom{n+m}{n}$。

一个易错点是当要求序列 $s_1=0$ 的时候无解，注意特判。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+10,mod=998244353;
int fac[N],ifac[N];
int f[N];
int n;
int s[N],t[N];

int qmi(int a,int k)
{
	int res=1;
	while(k)
	{
		if(k&1) res=res*a%mod;
		k>>=1;
		a=a*a%mod;
	}
	return res;
}

void init(int n)
{
	f[0]=1;
	for(int i=2;i<=n;i++) f[i]=f[i-2]*(i-1)%mod;
	fac[0]=1;
	for(int i=1;i<=n;i++) fac[i]=fac[i-1]*i%mod;
	ifac[n]=qmi(fac[n],mod-2);
	for(int i=n-1;i>=0;i--) ifac[i]=ifac[i+1]*(i+1)%mod;
}

int C(int a,int b)
{
	if(a<b) return 0;
	return fac[a]*ifac[b]%mod*ifac[a-b]%mod;
}

signed main()
{
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	
	cin>>n;
	init(n);
	int cnt=0,res=1,sum=0;
	s[1]=0;
	for(int i=2;i<=n;i++) s[i]=1;
	for(int i=1;i<=n;i++) cin>>t[i];
	if(t[1]==0) res=0;
	for(int i=n;i>1;i--) t[i]=(t[i]!=t[i-1]);
	t[1]=0;
	
	for(int i=1;i<=n;i++)
	{
		if(s[i]<t[i]) res=0;
		if(s[i]==t[i] && s[i]) res=res*f[cnt]%mod*C(sum/2+cnt/2,cnt/2)%mod,sum+=cnt,cnt=0;
		if(s[i]>t[i]) cnt++; 
	}
	res=res*f[cnt]%mod*C(sum/2+cnt/2,cnt/2)%mod,sum+=cnt,cnt=0;
	cout<<res<<"\n";
	
	return 0;
}
```

---

