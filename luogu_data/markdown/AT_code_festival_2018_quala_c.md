# AT_code_festival_2018_quala_c 半分

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_code_festival_2018_quala_c

## 题目描述

给定一个长度为 $N$ 的整数序列 $A_1,\ A_2,\ \ldots,\ A_N$。对该数列恰好进行 $K$ 次如下操作：

- 选择一个下标 $i$（$1 \leq i \leq N$），将 $A_i$ 除以 $2$，结果向下取整。

请计算经过 $K$ 次操作后，可能得到的不同数列的个数，并对 $10^9+7$ 取模。

## 输入格式

输入以以下格式从标准输入读入：

> $N$ $K$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3 2
0 3 4
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
3 100
1 1 1
```

### 样例输出 #2

```text
7
```

### 样例输入 #3

```text
5 7
10 12 15 20 30
```

### 样例输出 #3

```text
330
```

### 样例输入 #4

```text
7 1000000000
100261694256177806 55017793609323647 50568971510512136 98912633370372323 51937770757669401 50688484559490819 108712166294779912
```

### 样例输出 #4

```text
322647718
```

## 提示

## 限制条件

- $1 \leq N \leq 50$
- $0 \leq A_i \leq 10^{18}$（$1 \leq i \leq N$）
- $0 \leq K \leq 10^9$
- 所有输入值均为整数。

## 样例解释 1

初始时，数列 $A = [0, 3, 4]$，$K = 2$。经过 $K$ 次操作后，可能得到的数列有 $[0, 3, 4]$、$[0, 1, 2]$ 等。例如，数列 $[0, 3, 4]$ 可以这样实现：

- 选择 $i = 1$，数列变为 $[0, 3, 4]$。
- 再选择 $i = 1$，数列仍为 $[0, 3, 4]$。

又如，数列 $[0, 1, 2]$ 可以这样实现：

- 选择 $i = 2$，数列变为 $[0, 1, 4]$。
- 选择 $i = 3$，数列变为 $[0, 1, 2]$。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_code_festival_2018_quala_c 半分

- 作者：bitset_hard（UID 1831493）
- 发布时间：2026-12-20 11:30
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/6v4zad03

首先容易发现一个性质，$k$ 次操作不都是有效的，对于每一个数字 $a_i$ 有效数字最多只有 $\log a_i$ 次，所以对于前 $j$ 个数，总的有效操作数最多只有 $\min(k,\sum_{i=1}^{j}\log a_i)$ 次。  
那么可以这样设计状态，设 $dp_{i,j,k}$ 表示考虑前 $i$ 个数字，使用 $j$ 次操作，若 $k=0$，表示没有数字操作成 $0$，若 $k=1$，则表示至少有一个数字操作成 $0$。  
那么转移即为：
$$dp_{i,j,0}=dp_{i,j,0}+dp_{i-1,j-k,0}$$
$$dp_{i,j,1}=[j\ge \log_2{i}]\times(dp_{i - 1,j - \log_2 i,0} + dp_{{i - 1},{j - \log_2 i},1})(1\le i\le n,1\le j\le \min(k,\sum_{p=1}^{i}\log a_p))$$
其中如果 $P$ 为真，则 $[P]$ 为 $1$。如果 $P$ 为假，则 $[P]$ 为 $0$。  
这样的复杂度为 $\mathcal{O}(n\times \min(\sum_{i=1}^{n}\log_2 a_i,k))$，足以通过本题。
```cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair<int, int>
#define piii pair<pii, int>
#define pll pair<ll, ll>
#define plll pair<pll, ll>
#define pref static inline
#define fi first
#define se second
using namespace std;
const int MAXN = 55;
const int MOD = 1E9 + 7;
int ans, sum;
int n, k;
int lg[MAXN];
ll a[MAXN];
ll dp[MAXN][MAXN * MAXN][2];
namespace bitset_hard
{
    pref int l(ll x)
    { // log2(x)
        int cnt = 0;
        while (x)
        {
            cnt++;
            x /= 2;
        }
        return cnt;
    }
    pref void solve()
    {
        cin >> n >> k;
        for (int i = 1; i <= n; ++i)
        {
            cin >> a[i];
            lg[i] = l(a[i]);
        }
        dp[0][0][0] = 1; // 初始化
        for (int i = 1; i <= n; ++i)
        {
            sum = min(k, sum + lg[i]);
            for (int j = 0; j <= sum; ++j)
            {
                if (j >= lg[i]) // 操作次数足够的情况下，可以考虑将当前次数变成0
                    dp[i][j][1] = (dp[i - 1][j - lg[i]][0] + dp[i - 1][j - lg[i]][1]) % MOD;
                for (int k = 0; k <= min(j, lg[i] - 1); ++k)
                {
                    dp[i][j][0] = (dp[i][j][0] + dp[i - 1][j - k][0]) % MOD;
                    dp[i][j][1] = (dp[i][j][1] + dp[i - 1][j - k][1]) % MOD;
                }
            }
        }
        for (int i = 0; i <= sum; ++i)
            (ans = ans + dp[n][i][1]) % MOD;
        cout << (ans + dp[n][sum][0]) % MOD;
    }
};

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    bitset_hard::solve();
    return 0;
}
/*
bitset_hard
*/
```

---

### 题解 2：半分

- 作者：xixihaha2021（UID 595180）
- 发布时间：2024-01-06 18:10
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/sbtx7xt0

# [半分](https://www.luogu.com.cn/problem/AT_code_festival_2018_quala_c)
## 题意简述
给定一个长度为 $n$ 的序列，每个数可以进行 $k$ 次操作，操作后的数会变为原来的一半。求所有可能的序列数。
## 思路简述
这个问题的关键在于理解如何使用记忆化搜索来解决。我们可以定义一个三维的记忆化搜索表 $f_{i,j,k}$，其中 $i$ 表示我们已经考虑了前 $i$ 个数，$j$ 表示我们已经进行了 $j$ 次操作，$k$ 是一个标志，表示是否对任何数进行了最大次数的操作。

我们从第一个数开始，对于每个数，我们可以选择进行 $0$ 到 $a_i$ 次操作，其中 $a_i$ 是该数可以进行的操作数。对于每种选择，我们更新记忆化搜索表，并将操作次数减去我们选择的操作次数。

在这个过程中，我们需要注意两个特殊情况。一是当我们已经考虑了所有的数（即 $i=n$）时，如果我们对任何数进行了最大次数的操作，那么可能的序列数是剩余的操作数和最后一个数可以进行的操作数的最小值加 $1$；否则，可能的序列数是 $1$。二是当我们没有剩余的操作（即 $j=0$）时，可能的序列数是 $1$。

发现最多操作 $\sum_{i=1}^{n} \log_2a_i$ 次，在数据范围最大时，操作最多为 $3000$ 次，因此将 $k$ 与 $3000$ 取较小值。

最后，我们返回 $f_{1,k,0}$，即对前 $1$ 个数进行 $k$ 次操作，且没有对任何数进行最大次数的操作的可能序列数。
## 复杂度分析
### 时间复杂度分析
显然与记忆化搜索表的大小有关，因此为 $O(N\min(K,\sum_{i=1}^{N} \log a_i))$。
### 空间复杂度分析
显然 $O(N\min(k,\sum_{i=1}^{N} \log a_i))$。
## 代码实现
```cpp
#include <bits/stdc++.h>//导入万能头文件 
using namespace std;//使用std 
typedef long long ll;//定义长整型别名
ll n,k,tmp,a[55],f[55][3005][2],ans = 0;// n 是序列的长度，k 是操作的次数，tmp 是循环中使用的临时变量，a 是序列，f 是 dp 表，f[i][j][k] 表示对前 i 个数进行 j 次操作后的可能序列数，k 是一个标志，表示是否对任何数进行了最大次数的操作，ans 是最终答案
bool vis[55][3005][2];// vis 是一个布尔数组，标记一个状态是否已经被访问过
ll dfs(ll now1,ll now2,bool flg){// dfs 函数使用深度优先搜索解决问题
    if(vis[now1][now2][flg])return f[now1][now2][flg];//如果当前状态已经被访问过，直接返回结果
    vis[now1][now2][flg] = true;//当前状态已经被访问过，方便记搜 
    if(now1 == n){//如果所有的数都已经被考虑过
        if(flg == true)return f[now1][now2][flg] = min(now2,a[n]) + 1;//如果对任何数进行了最大次数的操作，可能的序列数是剩余的操作数和最后一个数可以进行的操作数的最小值加 1
        else return f[now1][now2][flg] = 1;//否则，可能的序列数是 1
    }//判断结束 
    if(now2 == 0)return f[now1][now2][flg] = 1;//如果没有剩余的操作，可能的序列数是 1
    ll ret = 0;//将返回值初始化为 0 
	for(ll i = 0;i <= min(a[now1],now2);i++)ret = (ret + dfs(now1 + 1,now2 - i,flg || (i == a[now1]))) % 1000000007;//遍历当前数可以进行的所有操作数
    return f[now1][now2][flg] = ret;//返回并记录 
}//函数定义结束 
int main(){//定义主函数 
    scanf("%lld%lld",&n,&k);//输入序列的长度和操作的次数
    if(k > 3000)k = 3000;//如果操作的次数大于 3000，将其设置为 3000
    for(ll i = 1;i <= n;i++){//循环输入 
        tmp = 0;//初始化 
        scanf("%lld",&a[i]);//输入序列
        while(a[i] > 0)tmp++,a[i] /= 2;//计算每个书可以进行的操作数 
        a[i] = tmp;//将原序列变成每个数可以进行的操作数 
    }//循环结束 
    printf("%lld\n",dfs(1,k,false));//输出可能的序列数
    return 0;//主函数结束，返回值为 0 
}//主函数定义结束 
```

---

### 题解 3：Solution - AT_Code_Festival_2018_QualA_C

- 作者：L01001101（UID 755120）
- 发布时间：2024-01-06 17:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ta7afpqs

[$\color{000000}\text{AT\_Code\_Festival\_2018\_QualA\_C 半分}$](https://www.luogu.com.cn/problem/AT_code_festival_2018_quala_c)

[$\color{000000}\text{C - 半分}$](https://atcoder.jp/contests/code-festival-2018-quala/tasks/code_festival_2018_quala_c)

显然可以发现 $x \leftarrow \left\lfloor \frac{x}{2} \right\rfloor$ 与 $\log_2 x$ 有关，且 $a_i$ 操作超过 $\log_2 a_i$ 次后继续操作 $a_i$ 的值不会产生变化，那么我们称**有效操作**为操作后值**会**产生变化的一次操作。

我们先考虑一下 $n,k$ 较小时的做法，可以想到暴力搜索。

我们将 $a_i$ 转化为其可以进行有效操作的次数，记为 $l_i$。

定义函数 $dfs(i,j)$ 表示操作到的位置 $i$，剩余的操作次数为 $j$ 的答案。

那么可以得到 $dfs(i,j)=\sum_{t=0}^{t \leq l_i \land t\leq k}dfs(i+1,j-t) \bmod Mod$。

但我们发现搜索到最后一个位置时，如果之前的数均不含 $0$，那么第 $n$ 项必须操作 $j$ 次，这样不好统计答案。

考虑可以多传递一个参数 $o \in \{0,1\}$ 表示之前的操作中，是否存在一个位置的值操作后变成了 $0$。

那么对于最后一项（第 $n$ 项），当 $o=1$ 时方案数为 $\min\{j,l_n\}+1$（因为其中的一些操作可以操作到前面值为 $0$ 的位置上），$o=0$ 时则为 $1$（只能操作在自己身上）。

那么就可以暴力搜索了。

---

但 $n,k$ 增大该如何做？

考虑优化。

由函数 $dfs(i,j,o)$ 可以发现，每层搜索的答案只取决于 $i,j,o$ 三个参数，所以在搜索的过程中会出现很多重复计算的情况，使用记忆化搜索即可获得更优的时间复杂度。

但上面的优化在 $k \leq 10^9$ 面前仍然无力，考虑继续优化。

通过观察发现对于序列的前 $i$ 项，有效操作最多 $\sum_{t=1}^i l_t$ 次，显然此时如果 $j$ 大于有效操作次数那么多出的部分显然不会对答案产生贡献，那么此时就可以令 $j=\min\{j,\sum_{t=1}^i l_t\}$ 进行优化了。

时间复杂度 $O(n \times \min\{\sum_{i=1}^n l_i,k\})$。

```cpp
#include<cstdio>
typedef long long LL;
const int N=60;
const int Mod=1e9+7;
int n,k;
int l[N],s[N];
int f[N][N*N][2];
inline LL read(){
	LL x=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9')ch=='-'?f=0:0,ch=getchar();
	while(ch>='0'&&ch<='9')x=(x<<3)+(x<<1)+(ch^48),ch=getchar();
	return f?x:-x;
}
inline int min(int a,int b){return a<b?a:b;}
inline int dfs(int i,int j,bool k){//等价于上文的函数 dfs(i,j,o)
	if(j>s[i])j=s[i];
	if(i==1)return k?min(j,l[1])+1:1;//由于维护了前缀和，改为倒着搜索，这里相当于上文讲的第 n 项的维护
	if(f[i][j][k])return f[i][j][k];
	int res=0;
	for(int t=0;t<=l[i]&&t<=j;++t)
		res=(res+dfs(i-1,j-t,k||(t==l[i])))%Mod;
	return f[i][j][k]=res;
}
int main(){
	n=read(),k=read();LL x;
	for(int i=1;i<=n;++i){
		x=read();
		while(x)++l[i],x>>=1;
		l[i]=min(l[i],k),s[i]=s[i-1]+l[i];
	}
	printf("%d\n",dfs(n,k,0)%Mod);
	return 0;
}
```

当然，本题也可以将 DFS 转换为 DP，下面贴一下 DP 的代码。

```cpp
#include<cstdio>
typedef long long LL;
const int N=60;
const int Mod=1e9+7;
int n,k;
int sum;
int ans;
int l[N];
int f[N][N*N][2];
inline LL read(){
	LL x=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9')ch=='-'?f=0:0,ch=getchar();
	while(ch>='0'&&ch<='9')x=(x<<3)+(x<<1)+(ch^48),ch=getchar();
	return f?x:-x;
}
inline int min(int a,int b){return a<b?a:b;}
int main(){
	n=read(),k=read();LL x;
	for(int i=1;i<=n;++i){
		x=read();
		while(x)++l[i],x>>=1;
	}
	f[0][0][0]=1;
	for(int i=1;i<=n;++i){
		sum=min(sum+l[i],k);
		for(int j=0;j<=sum;++j){
			if(j>=l[i])f[i][j][1]=(f[i-1][j-l[i]][0]+f[i-1][j-l[i]][1])%Mod;
			for(int k=0,t=min(j,l[i]-1);k<=t;++k)
				f[i][j][0]=(f[i][j][0]+f[i-1][j-k][0])%Mod,
				f[i][j][1]=(f[i][j][1]+f[i-1][j-k][1])%Mod;
		}
	}
	for(int i=0;i<=sum;++i)
		ans=(ans+f[n][i][1])%Mod;
	printf("%d\n",(ans+f[n][sum][0])%Mod);
	return 0;
}
```

---

