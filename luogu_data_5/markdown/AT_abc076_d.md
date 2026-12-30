# AT_abc076_d [ABC076D] AtCoder Express

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc076_d

## 题目描述

2168 年，AtCoder 公司不断发展壮大，最终决定建设一条名为 “AtCoder 特急” 的铁路。

现在，社长高桥君计划按如下方式运营 “AtCoder 特急” 的列车：

- 列车的行驶总时间为 $t_1 + t_2 + t_3 + \ldots + t_N$ 秒。
- 在最初的 $t_1$ 秒内，列车的速度不得超过 $v_1$ 米每秒。接下来的 $t_2$ 秒内，列车的速度不得超过 $v_2$ 米每秒。之后的 $t_3$ 秒及其后的每一段时间也同理。
- 在最后的 $t_N$ 秒内，列车的速度不得超过 $v_N$ 米每秒。

此外，受限于列车的性能，加速度必须在 $\pm 1\,\mathrm{m/s^2}$ 以内。同时，列车在出发和到达时都必须处于静止状态。

请你求出列车从出发到停下期间能够行驶的最大距离。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $t_1$ $t_2$ $t_3$ … $t_N$ $v_1$ $v_2$ $v_3$ … $v_N$

## 输出格式

请输出列车从出发到停下期间能够行驶的最大距离。只要绝对误差不超过 $10^{-3}$，即可视为正确。

## 样例

### 样例输入 #1

```text
1
100
30
```

### 样例输出 #1

```text
2100.000000000000000
```

### 样例输入 #2

```text
2
60 50
34 38
```

### 样例输出 #2

```text
2632.000000000000000
```

### 样例输入 #3

```text
3
12 14 2
6 2 7
```

### 样例输出 #3

```text
76.000000000000000
```

### 样例输入 #4

```text
1
9
10
```

### 样例输出 #4

```text
20.250000000000000000
```

### 样例输入 #5

```text
10
64 55 27 35 76 119 7 18 49 100
29 19 31 39 27 48 41 87 55 70
```

### 样例输出 #5

```text
20291.000000000000
```

## 提示

### 约束条件

- $1 \leq N \leq 100$
- $1 \leq t_i \leq 200$
- $1 \leq v_i \leq 100$
- 输入均为整数

### 样例解释 1

![](https://img.atcoder.jp/abc076/69c1f4241b608bc36f1f08dd4184d3f0.png)

- 最初的 $30$ 秒内，以 $1\,\mathrm{m/s^2}$ 的加速度加速，期间行驶 $450$ 米。
- 接下来的 $40$ 秒内，以 $30\,\mathrm{m/s}$ 匀速行驶，期间行驶 $1200$ 米。
- 最后的 $30$ 秒内，以 $-1\,\mathrm{m/s^2}$ 的加速度减速，期间行驶 $450$ 米。
- 总共可以行驶 $450 + 1200 + 450 = 2100$ 米。

### 样例解释 2

![](https://img.atcoder.jp/abc076/a3e07ea723f50df04461165bc2cc8890.png)

- 最初的 $34$ 秒内，以 $1\,\mathrm{m/s^2}$ 的加速度加速，期间行驶 $578$ 米。
- 接下来的 $26$ 秒内，以 $34\,\mathrm{m/s}$ 匀速行驶，期间行驶 $884$ 米。
- 再接下来的 $4$ 秒内，以 $1\,\mathrm{m/s^2}$ 的加速度加速，期间行驶 $144$ 米。
- 再接下来的 $8$ 秒内，以 $38\,\mathrm{m/s}$ 匀速行驶，期间行驶 $304$ 米。
- 最后的 $38$ 秒内，以 $-1\,\mathrm{m/s^2}$ 的加速度减速，期间行驶 $722$ 米。
- 总共可以行驶 $578 + 884 + 144 + 304 + 722 = 2632$ 米。

### 样例解释 3

![](https://img.atcoder.jp/abc076/77f821f590cb19d8e449303a102422dc.png)

- 最初的 $6$ 秒内，以 $1\,\mathrm{m/s^2}$ 的加速度加速，期间行驶 $18$ 米。
- 接下来的 $2$ 秒内，以 $6\,\mathrm{m/s}$ 匀速行驶，期间行驶 $12$ 米。
- 再接下来的 $4$ 秒内，以 $-1\,\mathrm{m/s^2}$ 的加速度减速，期间行驶 $16$ 米。
- 再接下来的 $14$ 秒内，以 $2\,\mathrm{m/s}$ 匀速行驶，期间行驶 $28$ 米。
- 最后的 $2$ 秒内，以 $-1\,\mathrm{m/s^2}$ 的加速度减速，期间行驶 $2$ 米。
- 总共可以行驶 $18 + 12 + 16 + 28 + 2 = 76$ 米。

### 样例解释 4

![](https://img.atcoder.jp/abc076/ebde8cbeb649ae7fd338180c0562ae0b.png)

- 最初的 $4.5$ 秒内，以 $1\,\mathrm{m/s^2}$ 的加速度加速，期间行驶 $10.125$ 米。
- 最后的 $4.5$ 秒内，以 $-1\,\mathrm{m/s^2}$ 的加速度减速，期间行驶 $10.125$ 米。
- 总共可以行驶 $10.125 + 10.125 = 20.25$ 米。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解 AT3601 【AtCoder Express】

- 作者：fly20040720（UID 27950）
- 发布时间：2019-05-26 09:48
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/12jek5nk

题意：	有一列车，要行使n个区间，第i个区间有ti秒，限速vi，开始和结束时速度必须是0，加速度的绝对值不能超过(1m/s)/s。问最多能走多远。

我们从简单的情况开始考虑。先假设只有一个限制条件，为在l~r内最快v，则最大速度S关于时间t的函数如下：

- S=v+l-t (0<=t<=l)
- S=v     (l<t<r)
- S=v+t-r (r<=t<=T)

现在我们加进去所有限制条件。同时，把初始和结束为0当成限制条件加入。这样可以在O(NT)时间确定所有区间的最大值。然后当成梯形求面积即可。

```cpp
#include<iostream>
#include<algorithm>
using namespace std;

int t[200],v[200],l[200],r[200],pt[200],d[50000];
	
int main()
{
	int n;
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>t[i];
		t[i]*=2;
		pt[i]=pt[i-1]+t[i];
	}
	for(int i=1;i<=n;i++)
	{
		cin>>v[i];
		v[i]*=2;
		l[i]=min(l[i-1],v[i]-pt[i]);
	}
	r[n]=0;
	for(int i=n-1;i>=0;i--)
		r[i]=min(r[i+1], v[i+1]-(pt[n]-pt[i]));
	for(int i=1;i<=n;i++)
		for(int j=pt[i-1];j<=pt[i];j++)
		{
			d[j]=min(l[i-1]+j, r[i]+(pt[n]-j));
			d[j]=min(d[j], v[i]);
		}
	double ans=0;
	for(int i=0;i<pt[n];i++)
		ans+=d[i]+d[i+1];
	printf("%.15f\n",ans/8.0);
}
```

---

### 题解 2：[ABC076D] AtCoder Express

- 作者：roger_yrj（UID 367521）
- 发布时间：2024-10-18 11:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/82gg41kb

通过观察可以发现，加速度只可能是 $+1,0,-1$ 中的一种。

我们考虑 DP：$f_{i,j}$ 表示当前在时间 $i$，速度为 $j$ 的最大路程。从 $f_{i,j-1/j/j+1}$ 转移即可。

但是时间和速度可能为小数怎么办呢？把速度和时间都 $\times 2$ 就行了。$f$ 的值同理。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=210,T=4e4+10;
int n,f[T][N],v[T],t,L[N],R[N];
int main(){
	memset(v,0x3f,sizeof(v));
	cin>>n;
	for(int i=1,x;i<=n;i++){
		cin>>x;
		L[i]=2*t,R[i]=2*t+2*x;
		t+=x;
	}
	for(int i=1,y;i<=n;i++){
		cin>>y;
		for(int j=L[i];j<=R[i];j++)v[j]=min(v[j],y*2);//暴力处理每个时间点的限速 
	}
	memset(f,-0x3f,sizeof(f));
	f[0][0]=0;
	for(int i=1;i<=2*t;i++){//DP 
		for(int j=0;j<=v[i];j++){
			if(j>0)f[i][j]=max(f[i][j],f[i-1][j-1]+2*j-1);
			f[i][j]=max(f[i][j],f[i-1][j+1]+2*j+1);
			f[i][j]=max(f[i][j],f[i-1][j]+2*j);
		}
	}
	printf("%.15f",f[2*t][0]/8.0);
}
```

---

### 题解 3：题解：AT_abc076_d [ABC076D] AtCoder Express

- 作者：YouJerry（UID 770108）
- 发布时间：2025-09-17 09:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a47k97p3

## 题目大意

给定一辆列车，$n$ 个时间段，每个时间段有一个限制速度。列车加速度大小不可以超过 $1$，要求在列车出发与到达是速度为 $0$。

请你求出列车从出发到停下期间能够行驶的最大距离。

## 解题思路

前置公式：$x=v_0t+\frac{1}{2}at^2$。

我们发现列车的加速度只会是 $0$,$-1$ 或 $1$。若一段是先加速，再匀速，最后再减速，那么显然等时间内匀速时的位移最大。并且若一段区间需要减速，最后再减速显然更优。

其次我们手玩一些样例可以发现一辆车的速度只会为 $\frac{1}{2}$ 的整数倍。

这是因为匀速运动速度越快位移越大，所以加速会加速到极限（若可以），减速会减速到小一位的限制速度（若需要）。但中途可能会出现这种情况。

![](https://img.atcoder.jp/abc076/ebde8cbeb649ae7fd338180c0562ae0b.png)


因为时间时整数，加速减速又要相同，所以车的速度只会为 $\frac{1}{2}$ 的整数倍。

所以我们再开始时将速度和时间乘上 $2$，避免出现小数。（这样速度就是 $1$ 的整数倍了。）

我们设 $dp_{i,j}$ 表示列车在第 $i$ 个时刻是速度为 $j$ 的最大位移，按照加速，匀速和减速转移即可。

### 易错点

时间这一维度因为算的是时间之和，所以最大值为 $n\times max_{time}\times 2$。

### 代码：

```c++
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=600,M=80200;
int n,t[N],v[N];
double dp[M][N];
signed main(){
	cin>>n;
	for(int i=0;i<N;i++)
		for(int j=0;j<N;j++) dp[i][j]=INT_MIN;
	dp[0][0]=0;
	for(int i=1;i<=n;i++) cin>>t[i],t[i]*=2,t[i]+=t[i-1];
	for(int i=1;i<=n;i++) cin>>v[i],v[i]*=2;
	for(int i=1;i<=n;i++)
		for(int j=t[i-1]+1;j<=t[i];j++)
			for(int k=0;k<=v[i];k++){
				dp[j][k]=dp[j-1][k]+k;
				if(k!=0) dp[j][k]=max(dp[j][k],dp[j-1][k-1]+0.5+k-1);
				if(k!=v[i]) dp[j][k]=max(dp[j][k],dp[j-1][k+1]-0.5+k+1);
			}
	printf("%.6lf",dp[t[n]][0]/4);
	return 0;
}
```

---

### 题解 4：题解：AT_abc076_d [ABC076D] AtCoder Express

- 作者：aCssen（UID 534296）
- 发布时间：2024-10-30 18:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/spj512c2

### Solution

提供另一种状态设计的方法。

考虑把每个时间段看做一个整体考虑，然后我们关注的是这段走完时的速度。所以设 $f_{i,j}$ 表示走完了前 $i$ 段，且走出第 $i$ 段的速度是 $j$ 的答案。

转移考虑枚举一个 $k$，表示上一段的速度，现在我们要从 $f_{i-1,k}$ 转移到 $f_{i,j}$，也就是要把速度从 $k$ 转到 $j$。

有一个大致的流程，就是整段运动的过程一定是加速 $\to$ 匀速 $\to$ 减速的过程，匀速是因为碰到了速度限制，减速是因为最后要达到 $j$。同时因为位移 $s=v_0t+\frac{1}{2}at^2$，先减速会使 $v_0$ 变小，肯定不优。同时也知道了，$a$ 一定会取到边界，因为匀速时的位移才是最大的，所以要尽快达到匀速，尽晚脱离匀速。

这样整个过程就很清晰，如果 $k<j$ 就会先加速到 $j$，如果 $k>j$ 最后会减速到 $j$。先把这一部分的量算出来，如果时间不够用就不合法；如果减速但是 $k$ 比当前的速度限制大，那么一定有一个位置是超了的，也不合法。否则就可以转移，考虑算出来能加速到多少。如果是加速就用 $j$，减速就用 $k$，因为整个过程是先加速的，加速的最大时间是总剩余的一半。如果不超速度限制就直接加速再减速，超了就加上一段匀速。

不能达到的状态不能赋成 $0$，要到 $-\infty$。时间复杂度 $\mathcal{O}(nv^2)$。

### Code

```cpp
#include<algorithm>
#include<iostream>
#include<cstdio>
#include<vector>
#define file(x) freopen(x".in","r",stdin);freopen(x".out","w",stdout);
using namespace std;
typedef long long ll;
namespace FastIO{
	template<typename T=int> T read(){
		T x=0;int f=1;char c=getchar();
		while(!isdigit(c)){if(c=='-') f=~f+1;c=getchar();}
		while(isdigit(c)){x=(x<<3)+(x<<1)+(c^48);c=getchar();}
		return x*f;
	}
	template<typename T> void write(T x){
		if(x<0){putchar('-');x=-x;}
		if(x>9) write(x/10);
		putchar(x%10+'0');
	}
	template<typename T> void Write(T x,char c='\n'){write(x);putchar(c);}
}
using namespace FastIO;
double f[105][105];
int t[105],v[105];
double calc(double v0,double vt,double a){
	return (vt*vt-v0*v0)/(2*a);
}
int main(){
	int n=read();
	for(int i=1;i<=n;i++)
		for(int j=0;j<=100;j++) f[i][j]=-1e9;
	for(int i=1;i<=n;i++) t[i]=read();
	for(int i=1;i<=n;i++) v[i]=read();
	for(int i=1;i<=n;i++){
		for(int j=0;j<=v[i];j++){
			for(int k=0;k<=v[i-1];k++){
				double Add=0;
				if(k<j){
					double rest=t[i]-(j-k);
					if(rest<0) continue;
					Add+=calc(k,j,1);
					double Ed=j+rest/2;
					if(Ed<=v[i]) Add+=2*calc(j,Ed,1);
					else Add+=(2*calc(j,v[i],1)+v[i]*(rest-2*(v[i]-j)));
				}
				if(k==j){
					double Ed=k+t[i]*0.5;
					if(Ed<=v[i]) Add+=2*calc(k,Ed,1);
					else Add+=(2*calc(k,v[i],1)+v[i]*(t[i]-2*(v[i]-k)));
				}
				if(k>j){
					double rest=t[i]-(k-j);
					if(rest<0||k>v[i]) continue;
					Add+=calc(k,j,-1);
					double Ed=k+rest/2;
					if(Ed<=v[i]) Add+=2*calc(k,Ed,1);
					else Add+=(2*calc(k,v[i],1)+v[i]*(rest-2*(v[i]-k)));
				}
				f[i][j]=max(f[i][j],f[i-1][k]+Add);
			}
		}
	}
	printf("%.12lf",f[n][0]);
	return 0;
}
```

---

