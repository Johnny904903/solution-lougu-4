# AT_arc132_c [ARC132C] Almost Sorted

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 状态合并
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc132_c

## 题目描述

给定一个由 $1,\dots,n$ 和 $-1$ 组成的数列 $a_1,\dots,a_n$，以及一个整数 $d$。请问有多少个满足以下条件的数列 $p_1,\dots,p_n$？请输出答案对 $998244353$ 取模后的结果。

- $p_1,\dots,p_n$ 是 $1,\dots,n$ 的一个排列。
- 对于 $i=1,\dots,n$，如果 $a_i\neq -1$，则 $a_i=p_i$（也就是说，可以通过将 $a_1,\dots,a_n$ 中的 $-1$ 项适当替换，得到 $p_1,\dots,p_n$）。
- 对于 $i=1,\dots,n$，有 $|p_i-i|\le d$。

## 输入格式

输入通过标准输入按以下格式给出。

> $n$ $d$ $a_1$ $a_2$ $\dots$ $a_n$

## 输出格式

请输出满足条件的数列个数对 $998244353$ 取模后的结果。

## 样例

### 样例输入 #1

```text
4 2
3 -1 1 -1
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
5 1
2 3 4 5 -1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
16 5
-1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```

### 样例输出 #3

```text
794673086
```

## 提示

## 限制条件

- $1 \le d \le 5$
- $d < n \le 500$
- $1 \le a_i \le n$ 或 $a_i = -1$
- 如果 $a_i \neq -1$，则 $|a_i-i| \le d$
- 如果 $i \neq j$ 且 $a_i, a_j \neq -1$，则 $a_i \neq a_j$
- 所有输入均为整数

## 样例解释 1

$(3,2,1,4)$ 和 $(3,4,1,2)$ 满足条件。

## 样例解释 2

将 $-1$ 替换后能得到的 $1,2,3,4,5$ 的排列只有 $(2,3,4,5,1)$。但该排列的第 $5$ 项不满足条件，因此答案为 $0$。

## 样例解释 3

请输出答案对 $998244353$ 取模后的结果。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：[ARC132C] Almost Sorted 题解

- 作者：Obviathy（UID 343342）
- 发布时间：2023-04-21 15:39
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/dsavwjjf

## Solution

本人太菜了，以至于不看标签不知道这是状压。

定义 $f_{i,S}$ 记录到第 $i$ 个位置时，它可以填的数与下标的差值的集合的答案。

我们发现这个差值的绝对值不超过 $d$，$d \le 5$ 所以最多只有 $11$ 种，状态压缩必然可行。

现在考虑如何转移。

首先我们枚举位置 $i$ 和集合 $S$。这里的集合 $S$ 指的是上一个位置，即 $i-1$ 时填的数的集合。

然后我们枚举该位置上能填的数：考虑枚举差值：
- 因为保证 $p$ 是一个排列，所以第 $i$ 个位置选的数一定不能在集合 $S$ 中存在；
- 需要保证现在选的数时可以选到的，即要么这个位置随意填数，要么这个位置本来就是要填的数；
- 保证不能越界。

满足以上条件之后，就可以进行状态转移了。方程为：
```cpp
f[i][(j | (1<<(d+k))) >> 1] = (f[i][(j | (1<<(d+k))) >> 1]+f[i-1][j])%mod
```
解释一下:

现在我们要对第 $i$ 个阶段进行决策，它的答案取决于我们所枚举的上一个阶段与那个集合对应的状态即 $f_{i-1,S}$（代码中用`j`）。

我们刚才枚举了一些差值，从中的到了一些合法的差值，这些差值在 $i-1$ 时没用过，现在要用了，所以就位运算把那一位变成 $1$（基本的操作了）。又因为我们的集合 $S$ 是 $i-1$ 的，所以对于现在的阶段 $i$，其每一个差值都要减小 $1$，那么右移一下即可。

## AC code:

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 505,mod = 998244353;
int n,d;
int a[N],f[N][2000];
int main(){
	cin >> n >> d;
	for(int i = 1;i <= n;i ++)cin >> a[i];
	f[0][0] = 1;
	for(int i = 1;i <= n;i ++)
		for(int j = 0;j < 1<<(d+d+1);j ++){
			if(!f[i-1][j])continue;
			for(int k = -d;k <= d;k ++)
				if((j>>(d+k)&1) == 0 && (a[i] == -1 || a[i] == k+i) && k+i <= n && k+i >= 1)f[i][(j | (1<<(d+k))) >> 1] = (f[i][(j | (1<<(d+k))) >> 1]+f[i-1][j])%mod;
		}
	cout << f[n][(1<<d)-1] << endl;
	return 0;
} 
```

---

### 题解 2：题解 [ARC132C] Almost Sorted

- 作者：cjh20090318（UID 577880）
- 发布时间：2024-08-29 16:37
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/b37gl5m7

做这道题的时候注意到了同名题目 [CF1730F Almost Sorted](https://www.luogu.com.cn/problem/CF1730F)，没想到都是状压 DP。

## 题意

参见[题意翻译](https://www.luogu.com.cn/problem/AT_arc132_c)。

## 分析

$d \le 5$ 的数据范围非常小，很容易想到状压。

设 $f_{i,S}$ 表示前 $i$ 个数 $[i-d,i+d]$ 的占用情况（不包含已经确定的）为 $S$ 时的方案数。

如果第 $i$ 个数已经确定，那么直接从 $i-1$ 的状态进行转移。

否则就枚举每一个可能的位置，再从上一个进行转移即可。

因为不好描述具体实现就看代码吧，时间复杂度 $O(nd2^d)$。

## 代码

```cpp
//the code is from chenjh
#include<cstdio>
#include<cmath>
using namespace std;
const int mod=998244353;
int n,d,a[505],p[505];
int f[505][1<<11];
int main(){
	scanf("%d%d",&n,&d);
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
		if(~a[i]){
			p[a[i]]=i;
			if(abs(a[i]-i)>d) return puts("0"),0; //已经确定的不符合条件直接判无解。
		}
	}
	**f=1;
	for(int i=1,mS=1<<(d<<1|1);i<=n;i++)
		if(p[i])for(int S=0;S<mS;++S){
			bool fl=1;
			for(int j=-d;j<=d;j++)if((i+j<1||i+j>n||~a[i+j])&&((S>>(j+d))&1)){fl=0;break;}//判断是否有被占用的不合法位置。
			if(fl)
				f[i][S]=(f[i-1][(S<<1)&(mS-1)]+f[i-1][(S<<1|1)&(mS-1)]);//从上一个状态转移，有两种情况。
		}
		else for(int S=0;S<mS;++S){
			bool fl=1;
			for(int j=-d;j<=d;j++)if((i+j<1||i+j>n||~a[i+j])&&((S>>(j+d))&1)){fl=0;break;}
			if(fl)for(int j=-d;j<=d;j++)if((S>>(j+d))&1)
				f[i][S]=(f[i][S]+(long long)f[i-1][((S^(1<<(j+d)))<<1)&(mS-1)]+f[i-1][((S^(1<<(j+d)))<<1|1)&(mS-1)])%mod;
		}
	int ans=0;
	for(int S=0,mS=1<<(d<<1|1);S<mS;++S)ans=(ans+f[n][S])%mod;//将所有情况求和。
	printf("%d\n",ans);
	return 0;
}
```

---

### 题解 3：solution - AT_arc132_c

- 作者：littlebug（UID 541634）
- 发布时间：2025-04-04 09:27
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7di60jom

## Solution

注意到 $d \le 5$，所以考虑状压。

注意到一个位置 $i$ 填什么数只与 $[i-d,i+d]$ 内的数是否已经填了有关，所以设 $f_{i,s}$ 为只考虑前 $i$ 个数，选了 $[i-d,i+d]$ 中的 $s$ 的方案数，于是考虑这一位填的是 $j$，那么有转移：

```cpp
f[i][s] += f[i-1][((s^(1<<j))<<1)%(1<<m)+(i-1-d>=1)]
```

简单分析一下：

- `((s^(1<<j))<<1)`：就是把 $j$ 扣掉之后忘前移一位，因为对于 $i-1$ 来说，$i$ 的取值集合是往后移了一位的。
- `%(1<<m)`：显然往前移之后，要把超出可选区间范围的数扣掉。其中 $m$ 是可选区间最大长度，即 $2d+1$。
- `+(i-1-d>=1)`：在我们往前移之后，显然空出来了一个 $0$，而这个位置只有 $i$ 前的数能取到，又因为每个位置都必须填数（~~废话~~），所以这个位置必须为 $1$。

时间复杂度 $O(2^mnm)$。

## Code

```cpp
int n,d,a[N],f[N][1<<11];

signed main()
{
    read(n,d),_::r(a,n);
    rep(i,1,n) if(a[i]!=-1 && abs(a[i]-i)>d) return cout<<0,0;

    int m=(d<<1)+1;
    f[0][0]=1;
    rep(i,1,n) rep(s,1,(1<<m)-1)
    {
        if(a[i]==-1) rep(j,0,m-1) s>>j&1 && add(f[i][s],f[i-1][((s^(1<<j))<<1)%(1<<m)+(i-1-d>=1)]);
        else s>>(a[i]-i+d)&1 && add(f[i][s],f[i-1][((s^(1<<(a[i]-i+d)))<<1)%(1<<m)+(i-1-d>=1)]);
    }

    write(f[n][(1<<d+1)-1]);

    return 0;
}
```

---

华风夏韵，洛水天依！

---

### 题解 4：ARC132C 题解

- 作者：intel_core（UID 117771）
- 发布时间：2023-08-29 10:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/v2wczhf1

注意到 $d\le 5$，所以每个位置替换 $-1$ 的选择数量最多只有 $11$ 种。

所以我们直接状压维护对于每个 $i$，$[i-5,i+5]$ 内的数的出现情况。

具体来讲，令 $f_{i,S}$ 表示选到了第 $i$ 个，$S$ 代表 $[i-5,i+5]$ 内的数的出现情况。

每次转移把 $S$ 右移一位，再把新加进来的数算进 $S$ 里，碰到 $-1$ 枚举转移即可。

复杂度 $O(2^{2d+1}n)$。

---

### 题解 5：！？压压？！

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-04-24 14:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ucj4y5ki

非常简单的一道题。

显然一个位置只有 $2d+1$ 个数可以填，同样地，一个数也只能填 $2d+1$ 个位置，因此只需压 $2d+1$ 位跑 dp 即可。

难度在于实现。不妨用 $f_{i,S}$ 表示填了 $[1,i]$ 的数，$[i-d,i+d]$ 这一段每一位有没有填数。

考虑转移。两种情况：

+ 当前数已经用过了。直接平移一位。

+ 当前数未被用过。先把状态平移一位，每一位未被填的都可以填上当前数。

注意平移的时候出去的一位必须为 $1$，因为后续该位不可能再被填上。

答案存在对应 $[n-d,n]$ 填了其余未填的状态里。

具体看代码喵。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod = 998244353;
int n, d, k, f[520][1 << 11 | 5], a[520], fnd[520], U;
void print(int u){
	for (int i = 2 * d; ~i; i--)
		cout << ((u & (1 << i)) >> i);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n >> d;
	k = 2 * d + 1;
	U = (1 << k) - 1;
	for (int i = 1; i <= n; i++){
		cin >> a[i];
		fnd[a[i]] = 1;
	}
	for (int i = n + 1; i <= n + d; i++)
		a[i] = -1;
	int sS = ((1 << d + 1) - 1);
	for (int i = 1; i <= d; i++)
		sS = sS << 1 | (a[i] != -1);
	f[0][sS] = 1;
	for (int i = 1; i <= n; i++){
		if (fnd[i] == 1){
			for (int S = (1 << k - 1); S < (1 << k); S++){
				int T = ((S << 1) & U) | (a[i + d] != -1);
				f[i][T] = (f[i][T] + f[i - 1][S]) % mod;
			}
		}else{
			for (int S = (1 << k - 1); S < (1 << k); S++){
				if (!f[S])
					continue;
				int T = ((S << 1) & U) | (a[i + d] != -1);
				for (int j = 0; j < k; j++)
					if (!(T & (1 << j)))
						f[i][T | (1 << j)] = (f[i][T | (1 << j)] + f[i - 1][S]) % mod;
			}
		}
	}
	cout << f[n][((1 << d + 1) - 1) << d];
	return 0;
}
```

---

### 题解 6：题解：AT_arc132_c [ARC132C] Almost Sorted

- 作者：yaoyuchen2021（UID 612070）
- 发布时间：2025-05-27 16:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dc4acltp

# 题目大意
给定长度为 $n$ 的由 $-1$ 以及 $1$ 到 $n$ 的数字组成的整数序列，求将序列中的所有 $-1$ 改为特定数字，使序列形成一个排列，且第 $i$ 个位置只允许出现 $(i-d,i+d)$ 的数的总方案数，对 $998244353$ 取模。

# 解题思路
注意到 $d$ 的范围只有 $5$，考虑状压。我们将 $(i-d,i+d)$ 范围内用过的数表示为 $1$，否则为 $0$，得到一个 $[0,2^{2d+1})$ 的数。枚举状态以及选哪一个数转移到下一位。转移方程见代码。

时间复杂度 $O(2^{2d+1}dn)$，可以通过本题。
# AC Code

```cpp
#include <bits/stdc++.h>
//#define int long long
using namespace std;
const int p=998244353;
int n,d,a[505],f[505][2500];
using namespace std;
signed main()
{
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin>>n>>d;for(int i=1;i<=n;i++)cin>>a[i];f[0][0]=1;
	for(int i=1;i<=n;i++)//枚举位置
	{
		for(int j=0;j<(1<<(d+d+1));j++)//枚举状态
		{
			if(!f[i-1][j])continue;
			for(int k=-d;k<=d;k++)//枚举选哪个数
			{
				if(j>>(d+k)&1)continue;//已经选过了
				if(a[i]!=-1&&a[i]!=k+i)continue;//不用选
				if(k+i>n||k+i<1)continue;//当前枚举的选的数不合法
				int x=(j|(1<<(d+k)))>>1;//选数后的状态
				f[i][x]=(f[i][x]+f[i-1][j])%p;//转移，勿忘取模
			}
		}
	}
	cout<<f[n][(1<<d)-1];
	return 0;
}
```
有些地方参考了第一篇题解，可能有点反直觉，将就一下吧（逃

---

### 题解 7：题解：AT_arc132_c [ARC132C] Almost Sorted

- 作者：iamajcer（UID 629377）
- 发布时间：2025-06-01 23:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/be5ake85

# 前言
太折磨我了，研究了很久终于懂了，遂写篇题解记录。

# 思路
首先是方案数，可以考虑 dp。其次你要构造一组排列，每个数只能用一次，你得知道那些数用过。恰巧 $d$ 较小，可以状压，记录当前位置附近数字的占用情况。

具体的，定义 $f[i][s]$，考虑第 $i$ 个位置，位置 $i$ 的邻域 $[i-d, i+d]$ 中数字的占用情况为 $S$ 的方案数。

$S$ 共 $2d+1$ 位（覆盖偏移量 $[-d, d]$），从低位到高位，$S_0$ 表示 $i+d$ 占用情况，$S_1$ 表示 $i+d+1$ 占用情况，以此类推。即第 $k$ 位为 $1$ 表示数字 $i + k + d$ 已被占用。

考虑由前一位转移就好。枚举位置 $i$ 填入的数字 $k$，需满足：

合法性：$k \in [1, n]$ 且 $|k - i| \leq d$。

固定值匹配：若 $a_i \neq -1$，则 $k$ 必须为 $a_i$。

未占用：$k$ 不在状态 $S$ 对应的占用集合中。

那转移方程就显然了：$f[i][S_{\text{new}}] \gets f[i][S_{\text{new}}] + f[i-1][S]$。

其中新状态 $S_{\text{new}}$ 的计算分两步：

1. 加入新数字：将 $k$ 的偏移量 $k + d$ 加入 $S$（即置第 $k+d$ 位为 $1$）。

2. 右移状态：保证 $S$ 只有 $2d-1$ 位。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N=505, M=(1<<11)+5, Mod=998244353;

int n, d, a[N], tot=0, f[N][M];
int main()
{
	scanf("%d%d", &n, &d);
	for (int i=1; i<=n; i++) scanf("%d", &a[i]);
	for (int i=1; i<=n; i++)
		if (a[i]!=-1 && abs(a[i]-i)>d)
		{
			printf("0");
			return 0;
		}
	
	tot=(1<<2*d+1), f[0][0]=1;
	for (int i=1; i<=n; i++)
	{
		for (int s=0; s<tot; s++)
		{
			for (int k=-d; k<=d; k++)
			{
				if (i+k<1 || i+k>n || (a[i]!=-1 && i+k!=a[i])) continue;
				if (s&(1<<k+d)) continue;
				
				int ns=(s|(1<<k+d))>>1;
				f[i][ns]=(f[i][ns]+f[i-1][s])%Mod;
			}
		}
	}
	
	printf("%d", f[n][(1<<d)-1]);
	return 0;
}
```

---

### 题解 8：ARC132C 解题报告

- 作者：Bolaris0717（UID 359113）
- 发布时间：2023-07-19 20:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2v7cw6nw

萌萌状压题。

显然要以 $i$ 前缀长度为阶段。

由于要求是个排列，我们就需要知道当前位之前有哪些数是填过的。

看到 $d$ 很小，那不难想到设计状态：$f_{i,S}$ 为 $i$ 前缀，$[i-d,i+d]\cap[1,n]$ 中整数是否被填的状态为 $S$ 的方案数。

转移自然是枚举当前位要填什么，然后将影响更新状态 $S$ 即可。

初值 $f_{0,0}=1$，答案是 $f_{n,2^d-1}$。

细节看代码：

```cpp
const int N=503,B=1<<11|3,_B=B^3,p=998244353;
il void Add(int&x,int y){return (x+=y)<p||(x-=p),void();}
bool*MS;
int n,m,a[N],f[N][B];
bool*MT;
void Solve()
{
  rd(n,m),**f=1;
  for(int i=1;i<=n;++i) rd(a[i]);
  for(int i=1;i<=n;++i) for(int j=0;j<1<<(m<<1|1);++j)
    if(~a[i])
      if(sd abs(a[i]-i)>m) return wrt(0),void();
      else j>>m-i+a[i]&1||(Add(f[i][(j|1<<m-i+a[i])>>1],f[i-1][j]),7);
    else
      for(int k=sd max(1,i-m);k<=sd min(n,i+m);++k) j>>m-i+k&1||(Add(f[i][(j|1<<m-i+k)>>1],f[i-1][j]),7);
  wrt(f[n][(1<<m)-1]);
  return;
}
```

---

