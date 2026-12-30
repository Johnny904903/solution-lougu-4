# AT_abc475_g [ABC475G] Has Many Divisors

- 难度：省选/NOI−（difficulty=6）
- 标签：搜索, 数论, 广度优先搜索 BFS, 深度优先搜索 DFS, 剪枝, 素数判断, 最大公约数 gcd
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc475_g

## 题目描述

给定整数 $N$ 和 $D$，其中 $N, D \geq 2$。

在所有不超过 $N$ 且不是 $D$ 的倍数的正整数中，找出一个约数个数最多的数。如果有多个这样的正整数，输出其中任意一个即可。

你需要解决 $T$ 组测试数据。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

其中第 $i$ 组测试数据为：

> $N$   $D$

## 输出格式

输出 $T$ 行，其中第 $i$ 行输出第 $i$ 组测试数据的答案。

## 样例

### 样例输入 #1

```text
4
10 2
17 4
2026 919
1000000000000 48
```

### 样例输出 #1

```text
9
15
1680
843291048600
```

## 提示

### 样例解释 1

不超过 $10$ 但不是 $2$ 的倍数的正整数为 $1, 3, 5, 7, 9$，它们的正约数个数分别为 $1, 2, 2, 2, 3$。因此，第一个测试用例输出 $9$。

对于第二个测试用例，除了样例输出中的 $15$，输出 $6, 10, 14$ 也是可以接受的。

### 数据范围

- $1 \leq T \leq 10$
- $2 \leq D \leq N \leq 10^{18}$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_abc475_g [ABC475G] Has Many Divisors

- 作者：manboo（UID 1276888）
- 发布时间：2026-09-13 12:37
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/r6j7htbe

见到 $\le N$，以及正因子个数最大，通常容易想到反素数。

对于 $x \in \mathbb{N}^+$，设 $g(x)$ 表示其因数个数。若 $x \in \mathbb{N}^+$ 满足 $\forall 0 < i < x,\ g(x) > g(i)$，则称 $x$ 为**反素数**。

例题：[P1463 反素数](https://www.luogu.com.cn/problem/P1463)。详见这篇 [题解](https://www.luogu.com.cn/article/q02hjnkt)。

求最大反素数 $x$，需要用到如下性质：

- $x$ 的因数个数最多，在此基础上 $x$ 最小。

- $x$ 的质因数必然是连续的最多九个最小的质数，且每个质因数的幂次不超过 $\log_2 n$。

- $x$ 的质因数幂次必然单调不递增。

因此，可以暴搜求 $x$。代码如下：

```c++
const int P[9] = {2, 3, 5, 7, 11, 13, 17, 19, 23};
int n, fac[9][31];
pair<int, int> ans;
void dfs(int pos, int x, int g, int lst){  // 当前到了第 pos 个质数，目前数字为 x，因数个数为 g，上一个质数的幂次为 lst。
	if(pos == 9){
		if(g > ans.first || (g == ans.first && x < ans.second)) ans = {g, x};  // 取因数个数最多者，在此基础上取最小者。
		return ;
	}
	for(int i = 0; i <= lst && fac[pos][i] && (long long)x * fac[pos][i] <= n; i++) dfs(pos + 1, x * fac[pos][i], g * (i + 1), i);
}
signed main(){
	n = read(), ans = {0, 0};
	for(int i = 0; i < 9; i++){
		fac[i][0] = 1;
		for(int j = 1; (long long)fac[i][j - 1] * P[i] <= n; j++) fac[i][j] = fac[i][j - 1] * P[i];
	}
	dfs(0, 1, 1, __lg(n));
	print(ans.second);
	return 0;
}
```

本题同样使用暴搜法求反素数，由于数据范围来到 $10^{18}$，质因数集合为 $\{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47\}$。

然而，本题具有特殊限制：不能是 $D$ 的倍数。

考虑将 $D$ 质因数分解，当然是不能全部分解的，只保留 $2, 3, 5, \dots, 47$ 的幂次。所以只要 $x$ 存在某个质因数的幂次小于 $D$ 的幂次，那么 $x$ 就不是 $D$ 的倍数。

因此，考虑对 DFS 加一维 $flag$ 表示目前的 $x$ 是否有质因数的幂次小于 $D$ 的幂次。由于所得到的反素数 $x$ 不含大于 $47$ 的质因数（即幂次为 $0$），所以如果 $D$ 存在大于 $47$ 的质因数，那么 $x$ 的对应幂次必然为 $0$，也就必然小于 $D$ 的幂次，此时 $flag$ 初值为 $1$。否则，$flag$ 初值为 $0$。

然而你会发现，对于 $N = 10, D = 2$，取 $x = 9$ 是最优的，可是 $9 =2^0 \times 3^2$，它的幂次不是单调不递增的呀！

回忆最大反素数的性质三，其成立的原因是，可以通过交换两个质因数 $p_1^{k_1}, p_2^{k_2}(k_1 < k_2)$ 的幂次，变成 $p_1^{k_2}, p_2^{k_1}(k_2 > k_1)$，得到因数个数相同，但比 $x$ 更小的数。

思考一下，$x$ 的某个质因数的幂次小于 $D$ 的幂次，这个质因数的意义是什么呢？

意味着，它的幂次必须是这样，不能动了，也就是不能进行交换。

因此，性质三里的幂次单调不递增，是不包括那些幂次小于 $D$ 的幂次的质因数的。在 DFS 的过程中，若当前质因数的幂次小于 $D$ 的幂次，则保留之前的 $lst$ 而不是 $i$ 作为新的 $lst$。

```c++
const int P[15] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47};
const int inf = (int)1e18;
int fac[15][60];
int n, d;
pair<int, int> ans;
int cnt[15];
inline bool divide(int x){
	for(int i = 0; i < 15; i++){
		cnt[i] = 0;
		while(x % P[i] == 0) x /= P[i], ++cnt[i];
	}
	return x > 1;
}
void dfs(int pos, int x, int g, int lst, bool flag){
	if(pos == 15){
		if(flag && g > ans.first) ans = {g, x};
		return ;
	}
	for(int i = 0; i <= lst && fac[pos][i] && x <= n / fac[pos][i]; i++)
		dfs(pos + 1, x * fac[pos][i], g * (i + 1), (i < cnt[pos] ? lst : i), flag | (i < cnt[pos]));
}
signed main(){
	for(int i = 0; i < 15; i++){
		fac[i][0] = 1;
		for(int j = 1; fac[i][j - 1] <= inf / P[i]; j++) fac[i][j] = fac[i][j - 1] * P[i];
	}
	for(int T = read(); T; T--){
		n = read(), d = read(), ans = {0, 0};
		dfs(0, 1, 1, __lg(n), divide(d));
		print(ans.second), _N_;
	}
	return 0;
}
```

---

### 题解 2：题解：AT_abc475_g [ABC475G] Has Many Divisors

- 作者：__O_v_O__（UID 752549）
- 发布时间：2026-09-13 10:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a5iggjl0

首先考虑没有 $D$ 时怎么做：我们可以直接爆搜，搜索每一个质因子的指数（实际只需搜索前 $25$ 个质数）。当然这样显然要爆，但是注意到 $2^3\times 3^4$ 这种一定没有 $2^4\times 3^3$ 优，因为它们因子个数都一样，而后者数值更小。所以我们钦定质因子的指数必须单调不升即可，这样即可通过。

现在有了 $D$，我们有一种自然的想法：像上面一样爆搜，遇到当前数是 $D$ 的倍数直接返回。然而如果 $D$ 是 $2^3$，最优解可能出现 $2^2\times 3^3$ 这样的形式，此时不满足指数单调不升所以我们搜不到。

然而我们发现，上述不满足单调不升的情况最多只会出现在一种质因子中，除去这个因子其他指数仍然满足条件。于是我们枚举这个质因子，给它一个特殊的上界限制（根据它在 $D$ 中的指数），然后同样搜索即可。复杂度没有变劣多少，仍然可以通过。

**AC code:**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int T,n,an,d,mx,k,nu;
int p[]={0,2,3,5,7,11,13,17,19,23,29,31,37
	,41,43,47,53,59,61,67,71,73,79,83,89,97};
void dfs(int c,int re,int x,int li){//当前的乘积，因子数，质数编号，以及上界
	if(x>25)return;
	if(re>an)an=re,mx=c;
	int cn=1,up=li+5,fl=0;//li+5是因为保险
	if(x==k&&nu<up)up=nu,fl=1;//如果是被特殊限制的质因子，更新上界
	if(up==0)dfs(c,re,x+1,li);
	for(int j=1;j<=up;j++){
		cn++;
		if(n/c<p[x])break;c*=p[x];
		if(c<=n)dfs(c,re*cn,x+1,(fl?li:j));
		//fl=1表示当前是被限制的因子，上界不受影响
		//否则更新上界为当前指数（为满足指数单调不升）
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin>>T;
	while(T--){
		cin>>n>>d,an=mx=0;
		int tp=d;
		for(int i=1;i<=25;i++){
			int no=0;
			while(tp%p[i]==0)tp/=p[i],no++;
			if(no>0){
				k=i,nu=no-1;//当前限制第i个，指数限制为D中指数-1
				dfs(1,1,1,61);
			}
		}
		if(tp>1)k=0,dfs(1,1,1,61);
		cout<<mx<<'\n';
	}
	return 0;
}
```

---

### 题解 3：题解：AT_abc475_g [ABC475G] Has Many Divisors

- 作者：Chegada_（UID 1837172）
- 发布时间：2026-09-13 06:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4j5pu89w

## Solution


题目大意是给定两个整数 $N$ 和 $D$，要求在不超过 $N$ 的所有正整数中，寻找一个**不是 $D$ 的倍数**的正整数，使得其**正约数个数最多**。

我们可以通过对 $D$ 的质因数分解去处理：

- 若一个数不是 $D$ 的倍数，说明 $D$ 的质因数分解中至少存在某个质因子 $p^e$，在所求数的质因数分解中对应的指数不能达到对应的限制，以此规避 $D$ 的倍数。
- 利用 BFS 或优先队列，在满足 $\le N$ 的前提下，从小到大引入小质因子，优先选择能使约数个数最大化的方案。
- 结合 **Pollard-rho** 算法快速对大整数 $D$ 进行质因数分解。

## 复杂度
* **时间复杂度**：单组测试数据的 **Pollard-rho** 分解复杂度为 $\mathcal{O}(D^{1/4})$。
* **空间复杂度**：$\mathcal{O}(K)$。

---

### 题解 4：AT_abc475_g [ABC475G] Has Many Divisors 题解

- 作者：linjunye（UID 745970）
- 发布时间：2026-09-13 09:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kxvhjp0z

不是很能理解为啥场上过的人很少。

首先“因数”本身就没有什么很有用的性质，再加上还有模 $d$ 不是 $0$ 的限制，让这个题比较诡异。

但是我们能注意到，对于一个因数很多的数，它的质因子种类数似乎并不多，且答案形态看起来并非很难确定。这提示我们用爆搜解决该题。

考虑唯一分解，$n=p_1^{q_1}p_2^{q_2}\cdots p_m^{q^m}$，则 $d(n)=(q_1+1)(q_2+1)\cdots(q_m+1)$。

于是乎，我们设计 `dfs(id,num,cnt)` 表示：到了第 $id$ 个质数，我拼凑成 $num$ 这个数，它的因数个数为 $cnt$。

另外我们需要记录当前爆搜到的数中，因数最多的数，以及它的因数个数。我们记作 $ansn$ 和 $ansx$。

直接搜长这样：

```cpp
void dfs(int id,int num,int cnt,int sy){
    if(sy==0)return;
    if(cnt>ansx){
        ansx=cnt;
        ansn=num;
    }
    if(id>25)return;
    int tot=0;
    int TT=n/num;
    while(TT>=p[id])tot++,TT/=p[id];
    if(tot==0)return;
    int limit=tot;
    int pw=1;
    for(int i=0;i<=limit;i++){
        dfs(id+1,num*pw,cnt*(i+1),sy*pw%d);
        pw*=p[id];
    }
    return;
}
```

可以发现，啥都过不去。

怎么办呢？我这里用了一个看起来挺牛的剪枝：

我们观察 $tot$，可以发现，后面能放的质数个数最多就是 $tot$。

我们放大一下，假设后面能放满这 $tot$ 个质数。那么我所能贡献的最大因子数记作 $A$。显然如果 $cnt\times A\le ansx$，我们就没有必要搜了，剪掉。

如何求这个 $A$？我们可以考虑 DP 预处理。

这个 DP 增长的可能比较快，保险起见，我的做法是：如果当前要放的质数 $\ge 5$，才运用。否则质因数会比较多，有可能爆 `long long` 什么的，再乘上 $cnt$ 就会有更麻烦的 corner case。

交一发后，我们能发现它跑的还是飞快的。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
using i64=long long;
constexpr int N=1000010;
constexpr int mod=998244353;
constexpr i64 INF=0x3f3f3f3f3f3f3f3fll;
constexpr int dx[]={-1,0,1,0};
constexpr int dy[]={0,-1,0,1};
constexpr int p[]={0,2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
int dp[110];
int n,d;
int ansx,ansn;
void dfs(int id,int num,int cnt,int sy){
    if(sy==0)return;
    if(cnt>ansx){
        ansx=cnt;
        ansn=num;
    }
    if(id>25)return;
    int tot=0;
    int TT=n/num;
    while(TT>=p[id])tot++,TT/=p[id];
    if(tot==0)return;
    if(p[id]>=5&&(__int128)cnt*dp[tot]<=ansx)return;
    int limit=tot;
    int pw=1;
    for(int i=0;i<=limit;i++){
        dfs(id+1,num*pw,cnt*(i+1),sy*pw%d);
        pw*=p[id];
    }
    return;
}
void solve(){
    cin>>n>>d;
    ansx=1,ansn=1;
    dfs(1,1,1,1);
    cout<<ansn<<"\n";
    return;
}
signed main(){
    ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
    dp[0]=1;
    for(int i=1;i<=30;i++){
        for(int j=1;j<=i;j++){
            dp[i]=max(dp[i],dp[i-j]*(j+1));
        }
    }
    int Tc=1;
    cin>>Tc;
    while(Tc--)solve();
	return 0;
}
/*

*/
```

另外将放置个数按倒序，也能有不错的效果，只不过单靠这个无法 AC。

放一个场上写的代码，删掉了没必要的调试痕迹和注释：

```cpp
#include<bits/stdc++.h>
#define int long long//场上为了避免没必要的 corner case 加上的，读者可以尝试关掉后跑一下，看看能快多少
using namespace std;
using i64=long long;
constexpr int N=1000010;
constexpr int mod=998244353;
constexpr i64 INF=0x3f3f3f3f3f3f3f3fll;
constexpr int dx[]={-1,0,1,0};
constexpr int dy[]={0,-1,0,1};
constexpr int p[]={0,2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
int dp[110];
int n,d;
int ansx,ansn;
void dfs(int id,int num,int cnt,int sy){
    if(sy==0)return;
    if(cnt>ansx){
        ansx=cnt;
        ansn=num;
    }
    if(id>25)return;
    int tot=0;
    int TT=n/num;
    while(TT>=p[id])tot++,TT/=p[id];
    if(tot==0)return;
    if(p[id]>=5&&(__int128)cnt*dp[tot]<=ansx)return;
    int limit=tot;
    int pw=1;
    for(int i=1;i<=limit;i++)pw*=p[id];
    for(int i=limit;i>=0;i--){
        dfs(id+1,num*pw,cnt*(i+1),sy*pw%d);
        pw/=p[id];
    }
    return;
}
void solve(){
    cin>>n>>d;
    ansx=1,ansn=1;
    dfs(1,1,1,1);
    cout<<ansn<<"\n";
    return;
}
signed main(){
    ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
    dp[0]=1;
    for(int i=1;i<=30;i++){
        for(int j=1;j<=i;j++){
            dp[i]=max(dp[i],dp[i-j]*(j+1));
        }
    }
    int Tc=1;
    cin>>Tc;
    while(Tc--)solve();
	return 0;
}
/*

*/
```

---

### 题解 5：题解：AT_abc475_g [ABC475G] Has Many Divisors

- 作者：Debug618（UID 558147）
- 发布时间：2026-09-13 10:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wrnyxchl

首先需要知道一个结论：$[1,n]$ 内的整数中，一定能找到一个因数个数最多的数  $x=p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_k^{\alpha_k}$，其中 $p_1=2$，$p_i$ 为**连续**的质数，满足 $\alpha_1\ge \alpha_2\ge\cdots\ge \alpha_k$。

说人话就是 $[1,n]$ 中的整数，一定能找到一个因数个数最多的数 $x$，它的质因数的幂单调不增（如果一个质数 $p$ 不是 $x$ 的质因数，将其的幂视为 $0$）。

证明也很容易，假设质因数的幂不是单调不增的，那么存在 $i<j$ 使得 $\alpha_i<\alpha_j$。如果交换这两个质因数的幂，由于因数个数 $y$ 的公式：

$$
y=(\alpha_1+1)(\alpha_2+1)\cdots(\alpha_k+1)
$$

交换两个质因数的幂不会改变 $y$，但这样交换会使得 $x$ 减小，意味着可能可以把更多的质数乘进去来增加因数个数，一定不劣。

在这样的限制下，由于越大的数乘上去越容易超过限制，搜索的时候质因数幂的上限下降很快，所以估计搜索空间不会很大。实际写个程序跑一下可以发现，$n=10^{18}$ 时，搜索次数也只有几十万。

然后根据这个限制条件搜索就可以了吗？并不行，因为还有“不能是 $d$ 倍数”的限制。

这个时候刚刚的结论就不成立了，考虑一个简单的反例：

$18=2\times3^2$，$12=2^2\times3$，如果 $n=18$、$d=4$，手算一下答案发现应该是 $18$，但显然 $18$ 质因子的幂并不单调不增。

这是因为，$d$ 的限制使得一部分质因子的幂可能有一个上限，导致它不能和别的质因子的幂随意交换。

考虑消除这个上限，这样就又可以随意交换了。

可以先固定一个质因数 $p_i$ 的幂 $\alpha_i$ 比 $p_i$ 在 $d$ 质因数分解中的幂小，那么组成的数一定不会是 $d$ 的倍数。这时可以直接跳过 $p_i$，并且不把它计入单调质因数的幂的序列中。

如果 $d$ 含有超过递归的最大质因数的质因数，那么即使不固定质因数，搜索到的数也一定不是 $d$ 的倍数，这时可以不固定直接搜索。

这样，除了被固定的质因数，其他的质因数的限制就都被消除了，而这些质因数的幂仍然可以随便交换，于是就又可以套用刚才的结论搜索了。

关于质因数搜到多大，可以按刚刚的结论写个程序，找到 $[1,10^{18}]$ 内因数最多的数，得到它的质因数分解，发现是：

$897612484786617600=2^8\times3^4\times5^2\times7^2\times11\times13\times17\times19\times23\times29\times31\times37$

由于 $d$ 的限制，可能会忽略掉一个质因数，所以可能需要往后扩展一个。于是可以考虑搜索到 $\ge41$ 的质数。

注意搜索到 $41$ 可能会出问题，因为刚刚得到的结果只能说明 $[1,10^{18}]$ 内因数最多的数最大质因数是 $37$，并不能说明更小的范围也是这样。但范围更小，因数个数最多的数的最大质因数反而更大的情况似乎并不多见。由于时间上很充裕，保险起见可以搜到 $43$ 或者更大。

赛时没想那么多，就只搜到了 $41$，也能过。~~还好过了要不然再吃一发罚时~~

实现起来挺简单的，具体参见代码。

:::info[Code]

```cpp
#include <bits/stdc++.h>
using namespace std; 

const int N = 13; 

int ps[N] = {
	2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 
	31, 37, 41
}; 
array<int, N> cnts; 

long long d, n, ans, fnum; // fnum: 被固定的质因数的贡献
int mx, fix, fcnt; // fix: 固定第几个质因数; fcnt: 固定的质因数有多少个

// now: 当前递归到第几个质数
// mul: 当前递归到的质因数组成的数
// cnt: 当前递归到的数的因数个数
// last: 上一个质因数放了多少个
void dfs (int now = 0, long long mul = 1, int cnt = 1, int last = 114) {
	if (now >= N) {
		if (cnt > mx) {
			mx = cnt; 
			ans = mul; 
		}
		return; 
	}
	if (now == fix) { // 如果当前质数被固定就按固定的递归
		if ((__int128_t) mul * fnum <= n) { // 记得判会不会超限
			dfs(now + 1, mul * fnum, cnt * (fcnt + 1), last); 
		}
		return; 
	}
	// 否则递归到超过 n 的限制，或者超过上一个质数的幂
	int p = ps[now]; 
	dfs(now + 1, mul, cnt, 0); // 当前质数不放相当于放 0 个
	for (int i = 1; (__int128_t) mul * p <= n && i <= last; i++) {
		dfs(now + 1, mul *= p, cnt * (i + 1), i); 
	}
}

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 
	
	int t; 
	cin >> t; 
	while (t--) {
		cin >> n >> d; 
		cnts.fill(0); mx = 0; 
		for (int i = 0; i < N; i++) {
			int p = ps[i]; 
			while (!(d % p)) {
				d /= p; 
				cnts[i]++; 
			}
		}
		if (d > 1) {
			fix = -1; dfs(); 
		} else {
			for (int i = 0; i < N; i++) { // 固定 ps[i]
				long long mul = 1; 
				int lim = cnts[i], p = ps[i]; 
				for (int j = 0; j < lim; j++) { // 放 j 个
					fix = i; fcnt = j; fnum = mul; 
					dfs(); mul *= p; 
				}
			}
		}
		cout << ans << '\n'; 
	}
    return 0; 
}

```

:::

## 闲话

赛时写 C 的时候不知道脑子发什么神金，觉得能折返两次不劣，遂跳 C。

写完 D 看 E 过的人这么少，并且看完感觉不会，遂开 F，不会，开 G，诶？感觉能暴力？

但是一开始忘记了质因子的幂单调不增的结论，打的纯暴力稍微剪枝，T 飞，多吃四发罚时。

---

### 题解 6：题解：AT_abc475_g [ABC475G] Has Many Divisors

- 作者：inperfectTower（UID 928986）
- 发布时间：2026-09-13 08:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zfvwzr62

本题可以暴搜。

首先需要知道 [反素数](https://www.luogu.com.cn/problem/P1463) 的搜索方法：

考虑到一定值域下质数个数很少，所以可以只考虑前 15 个质数。

然后反质数 $x$ 的质因数分解 $\prod \limits_{i = 1}^k p_i^{e_i}$ 一定满足 $e$ 单调不增，否则一定不优。

那么这样直接搜，可以看出我们的复杂度不会超过 $O(\log n)$ 的分拆数。这个值在 $n = 10^{18}$ 不超过 $10^3$。

那对于这个题呢？我们考虑 $D$ 的质因数分解：

- 如果有一个不在前 15 个质数中，那么这个 $D$ 不重要，我们不会搜出 $D$ 的倍数；
- 否则，我们就需要对于每一个 $D$ 有的质数，考虑强制使它的指数小于 $D$ 拥有这个质数的指数。

对于第二种情况，由于我们对指数设定了一个上界，对于那个单调不增的限制应当直接忽略我们考虑的那个质数。

这样暴搜就行了。

**这个题可能会炸 `long long`。**

::::info[code]
```
#include <bits/stdc++.h>
#define int ll
#define popc __builtin_popcount
#define ctz __builtin_ctz
#define lwb lower_bound
#define upb upper_bound
#define DEBUG
using namespace std;
using ll = long long;

const int kP[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47};

int t, n, d, cnt[15], ans, ansx;

void DFS(int cur, int x, int dc, int f, int lst) {
  if(cur == 15) {
    if(d > 1 || f) {
      if(ans < dc) ans = dc, ansx = x;
    }
    return ;
  }
  for(int i = 0, cx = x; i <= lst; i++, cx *= kP[cur]) {
    if(cnt[cur] && i < cnt[cur] && !f) DFS(cur + 1, cx, dc * (i + 1), 1, lst);
    DFS(cur + 1, cx, dc * (i + 1), f, i);
    if(cx > n / kP[cur]) break; // 否则炸 long long
  }
}

signed main() {
#ifndef DEBUG
  ios::sync_with_stdio(0);
  cin.tie(0), cout.tie(0);
#endif
  for(cin >> t; t--; ) {
    cin >> n >> d;
    for(int i = 0; i < 15; i++) {
      for(; !(d % kP[i]); d /= kP[i], cnt[i]++);
    }
    DFS(0, 1, 1, 0, 123);
    cout << ansx << '\n';
    ans = ansx = 0;
    fill(cnt, cnt + 15, 0);
  }
  return 0;
}
```
::::

---

### 题解 7：题解：AT_abc475_g [ABC475G] Has Many Divisors

- 作者：Muyangmiku（UID 933074）
- 发布时间：2026-09-13 14:04
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/q3j96xxr

先不考虑 $D$，这题就是个反素数。简单来说，对于 $1\leq x \leq N$，对 $x$ 进行质因数分解：
$$x=p_1^{e_1}p_2^{e_2}\cdots p_k^{e_k}$$
其约数个数为 $\tau(x)=\prod_{i=1}^{k}(e_i+1)$

我们构造的 $e_i$ 一定是单调不增的，否则可以通过交换使得约数个数不变而 $x$ 更小。

那么可以直接 DFS 搜索，参考 P1463。复杂度分析在最后边。

接下来再考虑 $D$。对于 $D$ 更大的质因数，我们实际上没必要分解。因为在构造“反素数”时，我们只会用到 $53$ 以内的素数，$53$ 以内的素数相乘就超过 $10^{18}$ 了。所以对于 $D$ 也只需要分解 $53$ 以内的素数。

要使得 $D \nmid x$，只需 $D$ 的一个质因数的指数比 $x$ 的大即可。我们考虑枚举这个质因数 $q$。先不考虑这个质数，对其他质数进行 DFS，在 DFS 的过程中，对于每次计算到的结果 $val$，我们最多可以乘上 $q^e$，其中 $e$ 是满足 $q^e\le \left\lfloor\frac{N}{val}\right\rfloor$ 的最大整数，当然也得小于 $D$ 中的指数。这可以用二分实现。

实际上，这题代码瞎搞就行了，复杂度分析才是关键。

设 $S(N)$ 为 DFS 访问的状态数。每个状态对应一个满足
$e_1\ge e_2\ge\cdots\ge e_k\ge1$ 且 $p_1^{e_1}p_2^{e_2}\cdots p_k^{e_k}\le N$
的指数序列。

由于 $p_i\ge2$，有：
$$2^{e_1+e_2+\cdots+e_k}\leq N,$$
因此，
$$e_1+e_2+\cdots+e_k\leq \lfloor\log_2N\rfloor$$
非递增正整数序列与整数拆分一一对应。设 $p(s)$ 为整数 $s$ 的拆分数，则：
$$S(N)\leq \sum_{s=0}^{\lfloor\log_2N\rfloor}p(s)$$

由整数拆分数的估计 $p(s)=O(e^{\sqrt{s}})$ 可得：

$$S(N)=O(e^{\sqrt{\log N}})$$
这是一个较宽松的上界，实际状态数还会受到质数乘积限制，因此会更少。整体复杂度 $O(kS(N)\log\log N)$，$k$ 为 $D$ 的质因数个数。实测跑得飞快。

### Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
using ll=long long;
const int N=16;
ll p[N]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53};
ll n,d,ans,mx,a[N],pw[65];
int tot,cnt;
bool flag;
void dfs(int pos,int lim,ll val,ll num){
    ll x=val,res=num;
    if(flag){
        int e=upper_bound(pw,pw+cnt,n/val)-pw-1;
        x*=pw[e];
        res*=e+1;
    }
    if(res>mx&&x%d!=0){
        mx=res;
        ans=x;
    }
    if(pos==tot) return;
    for(int i=1;i<=lim;i++){
        if(val>n/a[pos]) break;
        val*=a[pos];
        dfs(pos+1,i,val,num*(i+1));
    }
}
void work(ll q,int c){
    flag=(q!=0);
    tot=0;
    for(int i=0;i<N;i++){
        if(p[i]!=q) a[tot++]=p[i];
    }
    cnt=1;
    pw[0]=1;
    for(int i=1;i<c;i++){
        pw[cnt]=pw[cnt-1]*q;
        cnt++;
    }
    dfs(0,60,1,1);
}
void solve(){
    cin>>n>>d;
    ans=mx=1;
    work(0,0);
    ll x=d;
    for(int i=0;i<N-1;i++){
        int c=0;
        while(x%p[i]==0){
            x/=p[i];
            c++;
        }
        if(c) work(p[i],c);
    }
    cout<<ans<<"\n";
}
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
    int T;
    cin>>T;
    while(T--) solve();
    return 0;
}

```

---

