# AT_ddcc2020_final_a Div/de

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ddcc2020_final_a

## 题目描述

双胞胎姐妹 Yes 和 No 参加了在东京举办的编程竞赛。为了热身，她们决定在前往会场的新干线上玩一个游戏。

姐妹俩在纸上写下了 $N$ 个正整数。第 $i$ 个数为 $A_i$。

在游戏中，Yes 先手，No 后手，轮流进行如下操作：

- 从纸上选择一个大于等于 $2$ 的整数，将其替换为一个更小的正约数。

无法进行操作的一方判负。

当两人都采取最优策略时，Yes 和 No 谁会获胜？

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

如果 Yes 获胜，输出 `Yes`；如果 No 获胜，输出 `No`。

## 样例

### 样例输入 #1

```text
5
1 2 3 4 5
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
6
1 1 1 1 1 1
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
3
19 12 15
```

### 样例输出 #3

```text
No
```

### 样例输入 #4

```text
10
91 92 93 94 95 96 97 98 99 100
```

### 样例输出 #4

```text
No
```

## 提示

## 限制条件

- 所有输入均为整数。
- $1 \leq N \leq 100$
- $1 \leq A_i \leq 100\ (1 \leq i \leq N)$

## 样例解释 1

游戏的一个进行过程如下：

- Yes 将 $A_4$ 从 $4$ 替换为 $2$。
- No 将 $A_3$ 从 $3$ 替换为 $1$。
- Yes 将 $A_2$ 从 $2$ 替换为 $1$。
- No 将 $A_4$ 从 $2$ 替换为 $1$。
- Yes 将 $A_5$ 从 $5$ 替换为 $1$。
- No 无法再进行操作，Yes 获胜。

无论 No 如何操作，只要 Yes 采取合适的策略，No 都会先无法操作。

## 样例解释 2

一开始就无法进行操作，因此 No 获胜。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT_ddcc2020_final_a Div/de 题解

- 作者：hgckythgcfhk（UID 692274）
- 发布时间：2023-12-13 13:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/44s7ei7w

很明显，这是一个博弈论的题，做博弈论的题首先要考虑骗分，这里介绍一下博弈论的题的底层原理，以及不会任何博弈论模板怎样骗分。

我们把出度为 $0$，的状态定义为先手必败状态，后继状态有先手必败状态的叫先手必胜状态。

我们发现，我们可以找到所有先手必败状态建立反图，进行染色，判断表示初始状态的节点的颜色即可，这样就可以解决不会的博弈题骗不到分只能爆 $0$ 的问题了。

对于本题，考虑 $n=1$ 的情况每个数对它的约数有连边，$1$ 为先手必败局面，但是 $n$ 比较大时，发现状态会很多，当 $n=100$ 时，状态数达到 $100^{100}$，显然无法通过本题，考虑优化，发现我们不用关心每个数具体是几，只关心每个数到 $1$，的最长路径的长度即可，因为每次操作只会使当前数变小，不会回跳，发现从当前的数 $now$ 走一步到后继状态 $next$，和走很多步是一样的，所以我们只记录最长路的长度即可，这个时候发现，把所有向边视为无向边后，每个 $a$ 等价于一个大小为最长路的完全图，对于这种图，可以使用尼姆博弈，然后就做出来了。

由于本题是尼姆博弈模板（绿）和最长路模板（黄）的结合但有一定的思维难度，建议评蓝或绿。
```
#include<bits/stdc++.h>
using namespace std;
#define void inline void
#define int register unsigned
unsigned dp[101],a;
inline unsigned dfs(const int u){if(u==1)return 0;if(dp[u])return dp[u];for(int i=1;i<u;++i)if(u%i==0)dp[u]=max(dp[u],dfs(i)+1);return dp[u];}
signed main(){ios::sync_with_stdio(0);int n,x;cin>>n;
	while(n--)cin>>x,a^=dfs(x);cout<<(a?"Yes":"No");
}
```

---

### 题解 2：题解：AT_ddcc2020_final_a Div/de

- 作者：CuteSheep128（UID 553501）
- 发布时间：2024-08-26 09:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nmxt5l7i

我，草原。

好的如你所见，这是一道原题所以你可以水一发双倍经验。

我们发现这个东西非常的像 NIM 游戏，那么我们不妨找一找一个数的 $SG$ 函数，我们发现 $SG(\prod_i p_i^{k_i})=\sum_ik_i$，证明如下：

当 $n=1$ 时，不可以操作， $SG(1)=0$，

当 $n>1$ 时，假设 $[1,n-1]$ 都成立。

有 $S=\{SG(x) \mid   n \bmod x =0\}$

显然 这个集合内一定包含 $[0,\sum_ik_i-1]$ 的所有值然后得证。

当然我们要是重新思考，我们可以理解为在这些质因子中选取至少一个，然后可以理解为有 $\sum_ik_i$ 个石子。

无论如何显然我们像 NIM 游戏一样可以异或一起，就做完了。

[提交记录](https://atcoder.jp/contests/abc368/submissions/57068245)

---

### 题解 3：题解：AT_ddcc2020_final_a Div/de

- 作者：cuteradio（UID 996338）
- 发布时间：2024-08-26 09:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/amhjbxqd

# AT_ddcc2020_final_a Div/de 题解
## 思路
显然这是一道经典的博弈论，~甚至 atcoder 在 abc368 还放了一道一模一样的题~。

首先我们将每个数 $a_i$ 分解质因数，设 $x$ 为 $a_i$ 中质因数的个数（相同质因数也算）。则每次除一个数等同于从 $x$ 个质因数中拿出任意个（拿空后不能再拿，每次只能选一堆拿）。则该问题转化为[经典问题](https://www.luogu.com.cn/problem/P2197)。时间复杂度可以承受。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a,sum;
int fj(int x){
	int num=0;
	for(int i=2;i*i<=x;i++)
		while(x%i==0) x/=i,num++;
	if(x!=1) num++;
	return num;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a;
		sum^=fj(a);
	}
	if(sum!=0) cout<<"Yes";
	else cout<<"No";
	return 0;
}
```

---

### 题解 4：题解：AT_ddcc2020_final_a Div/de

- 作者：coding_goat（UID 928805）
- 发布时间：2024-08-24 22:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3l5k9clf

前置芝士：尼姆博弈

注意到对于每一个数都可以拆分成 $\prod p_i^{k_i}$，故每一个数可被操作 $\sum k_i$ 次。于是此题等同于尼姆博弈，用素数筛筛出一个数可被操作的次数，再用尼姆博弈的公式计算即可。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define mem(a,b) memset((a),(b),sizeof(a))
#define lb(x) ((x)&-(x))
#define lc(x) ((x)<<1)
#define rc(x) (((x)<<1)|1)
#define pb(G,x) (G).push_back((x))
using namespace std;
inline int read()
{
	int xx=0;int f=1;
	char c = getchar();
	while(c<'0'||c>'9')
	{
		if(c=='-') f = -1;
		c = getchar();
	}
	while(c>='0'&&c<='9')
	{
		xx = (xx<<1)+(xx<<3)+(c^48);
		c = getchar();
	}
	return xx*f;
}
#define maxn 200050
int n,a[maxn];
bool prime[maxn];
int cnt[maxn];
void pre_prime()
{
	for(int i=2;i<=100000;i++)
	{
		if(prime[i]) continue;
		for(int j=2;i*j<=100000;j++)
		{
			prime[i*j]=1;
			int x=i*j;
			while(x%i==0)
			{
				cnt[i*j]++;
				x/=i;
			}
		}
	}
}
signed main()
{
	n=read();
	pre_prime();
	for(int i=1;i<=n;i++)
	{
		a[i]=read();
	}
	int ans=1;
	int x=0;
	for(int i=1;i<=n;i++)
		if(prime[a[i]])
			x^=cnt[a[i]];
		else if(a[i]!=1) x^=1;
		else x^=0;
	if(x==0) ans^=1;
	cout<<(ans&1?"Yes":"No");
	return 0;
}
```

---

### 题解 5：AT_ddcc2020_final_a Div/de

- 作者：Genius_Star（UID 979266）
- 发布时间：2024-08-25 15:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pmbslva8

[**或许更好的阅读体验。**](https://www.cnblogs.com/rgw2010/p/18378963)

[双倍经验。](https://www.luogu.com.cn/problem/AT_abc368_f)

### 题意：

有 $n$ 堆石子，第 $i$ 堆有 $a_i$ 颗石子，每次可以拿走任意一堆石子数量任何数量的棋子，但是要保证拿走之后该堆的石子数量为原来的约数（不能不拿）。

问是先手必胜还是后手必胜。

$n,a_i \le 10^5$。

### 思路：

发现与 Nim 游戏类似，且全局信息公开，状态有限，故为公平组合游戏。

考虑构造**必胜状态**，设 $\operatorname{F}(a) = \operatorname{xor}\limits_{i=1}^n \operatorname{f}(a_i)$，若 $a_i = \prod\limits_{i=1}^k p_i^{q_i} (p_i \in prime)$，则 $\operatorname{f}(a_i) = \sum\limits_{i=1}^k q_i$。

手玩后容易发现：

- 当 $\operatorname{F}(a) \ne 0$ 时为**必胜态**。

- 当 $\operatorname{F}(a) = 0$ 时为**必败态**。

考虑证明。

- 当游戏无法进行时，即 $a = \{1,1,\cdots,1,1\}$ 时，因为 $1$ 没有质因子，故 $\operatorname{f}(1)=0$，因为任意个 $0$ 异或都得 $0$，故 $\operatorname{F}(a) = 0$，该状态为**必败态**。

- 若当前为**必胜态**，故绝对可以通过一些策略，使得下一个状态为**必败态**：

  - 定义 $\operatorname{F}(a)$ 二进制为 $1$ 的最高位为 $k$。
	  
  - 则必然有一个 $\operatorname{f}(a_i)$ 的第 $k$ 位为 $1$。

  - 考虑令 $\operatorname{f}(a_i)' \gets \operatorname{f}(a_i) \operatorname{xor} \operatorname{F}(a)$，因为 $\operatorname{F}(a)$ 的最高位为 $k$，这样就消去了 $\operatorname{f}(a_i)$ 第 $k$ 位的值，因为 $2^i > \sum_{i=0}^{i-1} 2^i$，故 $\operatorname{f}(a_i) \operatorname{xor} \operatorname{F}(a) < \operatorname{f}(a_i)$。

  - 现在我们来考虑下是否可以取石子使得 $\operatorname{f}(a_i)$ 变为小于它的任何数，容易发现是可以的，我们可以除掉任意质因子的任意次幂。

  - 此时 $\operatorname{F}(a)' = \operatorname{f}(a_1) \operatorname{xor} \operatorname{f}(a_2) \cdots \operatorname{f}(a_i) \operatorname{xor} \operatorname{F}(a) \operatorname{xor} \operatorname{f}(a_{i+1}) \cdots \operatorname{f}(a_n) = \operatorname{F}(a) \operatorname{xor} \operatorname{F}(a) = 0$。

  - 此时的后继状态 $\operatorname{F}(a)'$ 就是**必败态**了。

- 若当前为**必败态**：

  - 即 $\operatorname{F}(a) = 0$，即所有 $\operatorname{f}(a_i)$ 中二进制第 $j$ 位为 $1$ 数量为偶数，那么我们无论如何改变，肯定有至少一位的奇偶性发生变化，使得后继状态 $\operatorname{F}(a)' \ne 0$，为**必胜态**。

这样我们证明了只有当 $\operatorname{F}(a) \ne 0$ 时，先手必胜。

那么可以使用**线性筛**筛出每个数是被哪个质数给筛掉的，就可以快速求出一个数的**所有质因子幂次之和**。

时间复杂度为 $O(N \log W)$。

> 上面是给博弈论小白看的，但是如果您对博弈论颇为熟练，在发现我们可以将一个数的**所有质因子幂次之和**变为任何比它小的数时，就转化为了以**所有质因子幂次之和**为石子数的 Nim 游戏。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define Add(x,y) (x+y>=mod)?(x+y-mod):(x+y)
#define lowbit(x) x&(-x)
#define pi pair<ll,ll>
#define pii pair<ll,pair<ll,ll>>
#define iip pair<pair<ll,ll>,ll>
#define ppii pair<pair<ll,ll>,pair<ll,ll>>
#define fi first
#define se second
#define full(l,r,x) for(auto it=l;it!=r;it++) (*it)=x
#define Full(a) memset(a,0,sizeof(a))
#define open(s1,s2) freopen(s1,"r",stdin),freopen(s2,"w",stdout);
#define For(i,l,r) for(int i=l;i<=r;i++)
#define _For(i,l,r) for(int i=r;i>=l;i--)
using namespace std;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const ll N=1e5+10;
inline ll read(){
    ll x=0,f=1;
    char c=getchar();
    while(c<'0'||c>'9'){
        if(c=='-')
          f=-1;
        c=getchar();
    }
    while(c>='0'&&c<='9'){
        x=(x<<1)+(x<<3)+(c^48);
        c=getchar();
    }
    return x*f;
}
inline void write(ll x){
	if(x<0){
		putchar('-');
		x=-x;
	}
	if(x>9)
	  write(x/10);
	putchar(x%10+'0');
}
ll cnt;
ll P[N],F[N];
bool f[N];
void init(){
    For(i,2,N-1){
        if(!f[i]){
            P[++cnt]=i;
            F[i]=i;
        }
        For(j,1,cnt){
            if(i*P[j]>=N)
              break;
            F[i*P[j]]=P[j];
            f[i*P[j]]=1;
            if(i%P[j]==0)
              break;
        }
    }
}
int main(){
    init();
	int N;
	cin >> N;
	vector<int> A(N);
	for (int i = 0; i < N; i++){
		cin >> A[i];
	}
	int g = 0;
	for (int i = 0; i < N; i++){
		if (A[i] == 1){
			continue;
		}
		int c = 0;
        while(A[i]>1){
            A[i]/=F[A[i]];
            c++;
        }
		g ^= c;
	}
	if (g != 0){
		cout << "Yes" << endl;
	} else {
		cout << "No" << endl;
	}
}
```

---

### 题解 6：题解：AT_ddcc2020_final_a Div/de

- 作者：liruixiong0101（UID 705526）
- 发布时间：2024-08-25 21:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9d9bhqb9

# at_ddcc2020_final_a Div/de
题目链接：<https://atcoder.jp/contests/ddcc2020-final/tasks/ddcc2020_final_a>

这题其实有双倍经验：<https://atcoder.jp/contests/abc368/tasks/abc368_f>，数据其实可以开到 $10^5$。

## 题意：
Yes 和 No 在玩一个游戏。给定一个长度为 $n$ 的序列 $a_1,a_2,\cdots,a_n$，每次操作 Yes 或 No 可以选择序列中的一个数，将其变成其因数（但不能不变），请问若 Yes 先手，双方都已最佳方式玩游戏，谁会取胜。（$1\le n\le 100,1\le a_i\le 100$）

## 思路：
先将每个 $a_i$ 分解质因数，发现操作就相当于在 $a_i$ 的质因数中去掉几个（但不能不去），质因数全去掉就不能继续对 $a_i$ 操作。设 $c_i$ 为 $a_i$ 的质因数个数（可以用筛法求出），那么题目就转化成了 Nim 游戏。

## 代码：
<https://atcoder.jp/contests/ddcc2020-final/submissions/57132263>

---

