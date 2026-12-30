# AT_joi2014ho2 IOI 饅頭 (IOI Manju)

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2014ho2

## 题目描述

Incredible Okashi Inc. 是一家生产“极其美味的点心（incredible okashi）”的公司。这里简称为 IOI 社。IOI 社制作了特制的 IOI 馒头，并决定将其出售。IOI 社制作了 $M$ 种不同的馒头，每种各 $1$ 个。制作出的 $M$ 个馒头大小相同，但每个口味不同，因此价格也各不相同，第 $i$ 个（$1 \leq i \leq M$）馒头的价格为 $P_i$ 日元。

顺便问一下，你知道 Just Odd Inventions 公司吗？这家公司的业务是“只是奇怪的发明（just odd inventions）”，这里简称为 JOI 社。IOI 社决定向 JOI 社订购用于装馒头的高级盒子。JOI 社生产的馒头盒有 $N$ 种，第 $j$ 种（$1 \leq j \leq N$）盒子最多可以装 $C_j$ 个馒头，售价为 $E_j$ 日元。在这 $N$ 种盒子中，可以选择任意种类（可以为 $0$ 种，也可以为 $N$ 种），每种最多订购 $1$ 个，并将馒头分装进这些盒子中作为套装进行销售。每个馒头套装的售价为其中所含馒头价格的总和。

假设所有馒头套装都能售出，IOI 社能够获得的最大利润是多少？这里的利润指的是售出馒头套装的总价格减去订购盒子的总价格。未装入盒子的馒头将由 IOI 社的员工享用，不计入利润。

## 输入格式

从标准输入读取以下数据。

- 第 $1$ 行包含两个整数 $M,\ N$，用空格隔开，表示有 $M$ 个馒头，$N$ 种盒子。
- 接下来的 $M$ 行，第 $i$ 行（$1 \leq i \leq M$）包含一个整数 $P_i$，表示第 $i$ 个馒头的价格。
- 接下来的 $N$ 行，第 $j$ 行（$1 \leq j \leq N$）包含两个整数 $C_j,\ E_j$，用空格隔开，表示第 $j$ 个盒子最多可装 $C_j$ 个馒头，售价为 $E_j$ 日元。

## 输出格式

请输出 IOI 社能够获得的最大利润（以日元为单位的整数），占一行。

## 样例

### 样例输入 #1

```text
4 3
180
160
170
190
2 100
3 120
4 250
```

### 样例输出 #1

```text
480
```

### 样例输入 #2

```text
2 2
1000
2000
1 6666
1 7777
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10 4
200
250
300
300
350
400
500
300
250
200
3 1400
2 500
2 600
1 900
```

### 样例输出 #3

```text
450
```

## 提示

## 任务

给定每个馒头的价格，以及每个盒子的容量和价格，编写程序求出 IOI 社能够获得的最大利润。

## 限制

所有输入数据满足以下条件：

- $1 \leq M \leq 10\,000$。
- $1 \leq N \leq 500$。
- $1 \leq P_i \leq 10\,000$（$1 \leq i \leq M$）。
- $1 \leq C_j \leq 10\,000$（$1 \leq j \leq N$）。
- $1 \leq E_j \leq 10\,000$（$1 \leq j \leq N$）。

## 子任务

### 子任务 1 [25 分]

满足 $N \leq 10$。

### 子任务 2 [35 分]

满足 $C_j \leq 10$（$1 \leq j \leq N$）。

### 子任务 3 [40 分]

无额外限制。

## 样例解释 1

在此例中，订购第 $1$ 个盒子（$100$ 日元）和第 $2$ 个盒子（$120$ 日元），例如将第 $1$ 个盒子装入第 $1$ 个和第 $2$ 个馒头，作为 $180 + 160 = 340$ 日元的套装出售，将第 $2$ 个盒子装入第 $3$ 个和第 $4$ 个馒头，作为 $170 + 190 = 360$ 日元的套装出售，则 IOI 社的利润为 $700 - 220 = 480$ 日元。

## 样例解释 2

-

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT923题解

- 作者：Marsrayd（UID 254305）
- 发布时间：2021-08-25 20:58
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/p0a4jlzc

## [题目传送门](https://www.luogu.com.cn/problem/AT923)
## 前置芝士
- 基础 dp 模型：背包问题。
- ```sort``` 的使用方法（应该没人手写排序吧qwq）。
- 前缀和的使用。

~~看，前置芝士谁都会，这题一定一道大水题吧。~~

## $\texttt{Solution}$
### 题意简述：
给定 $m$ 个卖价为 $P_i$ 的馒头，$n$ 个容量为 $C_i$ 价格为 $E_i$ 的箱子（不能重复购买）用来装馒头卖，求最大收益。
### 思路：
看到题面“你可以购买一些箱子，并往里面装入馒头，但装入数量不能超过箱子的容量之和。这些馒头将被出售并获得相应的钱数。”这句话有没有很眼熟？我们将箱子的容量 $C_i$ 看作背包问题中物品的重量，将箱子的价格 $E_i$ 看作背包问题中物品的价值，这不就是背包问题吗？又因为本题一个箱子不能重复购买，所以我们很容易可以使用 0/1 背包的 方法求出已购买的箱子总容量为 $j$ 时，最少花费为 $dp_j$ 个馒头。

但是这题不同的是，购买的箱子的总容量为 $j$ 时，能装下 $j-x$ 个馒头（其中$x\le j$），也就是说 $dp_j=\min dp_{j+x}$ 其中 $x\ge 0$ 所以我们在 $dp$ 时要这么写：

```cpp
	for(int i=1;i<=n;i++)
	{
		for(int j=m;j>=c[i];j--)
		{
			dp[j]=min(dp[j],dp[j-c[i]]+e[i]);
		}
		for(int j=m-1;j>=1;j--)
		{
			dp[j]=min(dp[j],dp[j+1]);
		}
	}
```
还有一个细节就是 $C_i$ 可能会大于 $m$ 。也就是说背包的第 $2$ 维可能会大于 $m$ ，会很大很大。甚至会 $\texttt{TLE}$，$\texttt{MLE}$ ，但是我们顶多只需要容量为 $m$ 的箱子。所以我们可以将箱子的容量 $C_i$ 与 $m$ 取 $\min$ 就可以避免这种情况了。

我们求出了箱子总容量为 $x$ 时的最小花费时，再用取 $x$ 个馒头时最大的总卖价减去它，就是卖出了 $m$ 个馒头时的最大获利，最后我们再枚举 $x,x\in[1,m]$ 即可求出题目要求的答案。

时间复杂度：$\mathcal{O}(nm)$

这题就这么简单愉快的结束了，大家是不是觉得很水啊。连我这个大蒟蒻都能不看题解 $\texttt{AC}$ 本题。

完结撒花。

等等……

$\texttt{AC CODE}$

```cpp
#include<bits/stdc++.h>
#define LL long long
#define inf 1000000000
using namespace std;
const int MAX=100010;
int n,m,p[MAX],c[MAX],e[MAX];
LL dp[MAX],sum[MAX],ans;
bool cmp(int a,int b)
{
	return a>b;
}
int main()
{
	scanf("%d%d",&m,&n);
	for(int i=1;i<=m;i++) scanf("%d",&p[i]),dp[i]=inf;
	for(int i=1;i<=n;i++) scanf("%d%d",&c[i],&e[i]),c[i]=min(c[i],m);
	sort(p+1,p+m+1,cmp);
	for(int i=1;i<=m;i++) sum[i]=sum[i-1]+p[i];
	for(int i=1;i<=n;i++)
	{
		for(int j=m;j>=c[i];j--)
		{
			dp[j]=min(dp[j],dp[j-c[i]]+e[i]);
		}
		for(int j=m-1;j>=1;j--)
		{
			dp[j]=min(dp[j],dp[j+1]);
		}
	}
	for(int i=1;i<=m;i++)
	{
		ans=max(ans,sum[i]-dp[i]);
	}
	printf("%lld\n",ans);
	return 0;
}
```

~~最后：不要脸的求一波赞~~。

---

### 题解 2：AT_joi2014ho2题解

- 作者：IsaacX（UID 631576）
- 发布时间：2022-11-15 19:08
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/zo1pc8ii

# [IOI 饅頭](https://www.luogu.com.cn/problem/AT_joi2014ho2)
~~模拟赛的时候没看到这题所以写个题解纪念一下。~~
# 题意简明
你有 $m$ 个大小相等且有价格的馒头和 $n$ 个有容积与价格的盒子，每种馒头和盒子只有一个，可以把馒头装进盒子里。

一个盒子带来的利润 $=$ 盒内馒头的总价值 $-$ 盒子的价格。求最大可能的利润。
# 思路分析
## 设状态
看完题面，刻在 DNA 里的经验告诉我们这题应该是个 [0/1 背包](https://www.luogu.com.cn/paste/1qtp07x1)。于是，我们往背包的方向去想。我们把每个盒子看成一个物品，把盒子的**价格**看成物品的**价值**，把盒子的**容积**看成物品的**重量**，把**馒头**看成要获得的**总价值**。那么 $dp_i$ 就表示装 $i$ 个馒头所需要的最小代价。状态就搞定了。
## 推方程
这时候可能有人会问：我们希望盒子的价格尽量小，但希望物品的价值尽量大。怎么能把这两个看起来相反的状态联系在一起呢？

没错，这就是本题和 0/1 背包的区别。本题中，我们希望 $dp_i$ 的值尽量小，也就是使成本更小。然后我们就得出了方程。
$$dp_i=\min(dp_i,dp_{i-c_j}+e_i)$$
其中，$j$ 为当前枚举到的盒子。大家应该也发现了，本题方程中取 $\min$，0/1 背包中取 $\max$。
## 看细节
在高兴的打完代码后，发现 WA 了。仔细检查后发现，本题中的 $c_i$ 并不一定小于 $m$。也就是说，**有些盒子不能百分之百利用**。当 $c_i>m$ 时，取 $c_i=m$ 即可。同样的，要取 $dp_i=\max(dp_i,dp_j)$，$1\le i<j\le n$。

馒头的大小是一样的，但价值不一样，那肯定选价值大的呀，可以先 $sort$ 一遍。计算答案时，我们已经求出了装 $i$ 个馒头的最小花费。那么答案为 $ans=\max(sum_i-dp_i)$。其中 $sum_i$ 是用前缀和处理出来的前 $i$ 大的馒头价值之和。

总复杂度 $O(nm)$，输出记得换行哟。
# 代码实现
```cpp
#include <bits/stdc++.h>
using namespace std;
int n,m,a[10005],c[505],v[505],dp[10005],sum,ans;
bool cmp(int x,int y)
{
	return x>y;
}
int main()
{
	scanf("%d%d",&m,&n);
	for(int i=1;i<=m;i++)
	{
		scanf("%d",&a[i]);
		dp[i]=1e9;
	}
	sort(a+1,a+m+1,cmp);
	for(int i=1;i<=n;i++)
	{
		scanf("%d%d",&c[i],&v[i]);
		c[i]=min(c[i],m);//细节
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=m;j>=c[i];j--)
		{
			dp[j]=min(dp[j],dp[j-c[i]]+v[i]);
		}
		for(int j=m;j>1;j--)
		{
			dp[j-1]=min(dp[j-1],dp[j]);
		}
	}
	for(int i=1;i<=m;i++)
	{
		sum+=a[i];//前缀和
		ans=max(ans,sum-dp[i]);
	}
	printf("%d\n",ans);//记得换行
	return 0;
}
```
希望本篇题解可以帮到大家！！！

---

### 题解 3：题解 AT923 【IOI饅頭（IOI Manju）】

- 作者：君のNOIP。（UID 250469）
- 发布时间：2020-03-23 21:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s64n7ru0

~~很显然の背包。~~

------------
#### 数据范围：

- $ 1≤M≤10000 $

- $ 1 \le N \le 500 $

- $ 1 \le P_i,C_i,E_i \le 10000$


------------

#### ~~错误思路：~~

~~第一眼：什么鬼，不会做。~~

片刻：哦，就是一个简单の**背包**。

$ dp_i $ 表示花 $ i $ 买箱子能装の馒头数。

代码打一半：等等，时间复杂度好像不太对， 500 $\times$ 10000 $\times$ 10000 = ???


------------

#### 正片开始：

- 首先将馒头价格从大到小**排序**，然后随便搞个**前缀和**表示取前 $i$ 个馒头の最大价值。

- 于是我们发现最多就10000个馒头，可以使 $ dp_i $ 表示装 $i$ 个馒头の最小花费。

**时间复杂度：** $O(NM) $


------------
**细节(~~修bug~~)：**

- 初始化： $dp_i = +oo $ , $dp_0 = 0$

- $ans = max( sum_i - dp_i )$

- 此时我们发现样例1过不了。

- 以及：
```cpp
1 1
100 
3 1
```


------------

- 后者很简单，将箱子容量与 $m$ 取最小值。

- 关于前者，我们可以发现如当 $dp_3 = 100$ , $dp_1,dp_2$ 很显然也应更新至100。

------------


#### 给出两种写法：

#### 写法一： $dp$ 开两倍数组，最后只更新一次 $dp$ ，空间换时间 :


------------
```cpp
#include<cstdio>
#include<iostream>
#include<algorithm>
#include<cstring>
#include<cmath>
using namespace std;
#define G() Cr=getchar()
#define LL long long
int Xr;char Cr;
inline int  rd(){
	Xr=0;G();
	while(Cr<'0'||Cr>'9')G();
	while(Cr>='0'&&Cr<='9')Xr=(Xr<<1)+(Xr<<3)+Cr-'0',G();
	return Xr;
}
#define MAX_N 505
#define MAX_M 20005
int n,m;
int a[MAX_M];
int c[MAX_N],va[MAX_N];
int sum[MAX_M];
int dp[MAX_M];
int ans;

bool comp(int x,int y){
	return x>y;
}
int main(){
	m=rd(),n=rd();
	for(int i=1;i<=m;i++)a[i]=rd();
	sort(a+1,a+1+m,comp);
	for(int i=1;i<=m;i++)sum[i]=sum[i-1]+a[i]; 
	
	for(int i=1;i<=n;i++)c[i]=rd(),c[i]=min(m,c[i]),va[i]=rd();
	for(int i=1;i<=m<<1;i++)dp[i]=99999999;
	for(int i=1;i<=n;i++)
		for(int j=m<<1;j>=c[i];j--)
			dp[j]=min(dp[j],dp[j-c[i]]+va[i]);
		
	for(int j=(m<<1)-1;j>=1;j--)dp[j]=min(dp[j],dp[j+1]);
	
	for(int i=1;i<=m;i++)ans=max(sum[i]-dp[i],ans);
	cout<<ans<<endl;
}
```


------------

#### 写法二： 每个箱子取完都更新 $dp$ ，时间换空间：

------------
```cpp
#include<cstdio>
#include<iostream>
#include<algorithm>
#include<cstring>
#include<cmath>
using namespace std;
#define G() Cr=getchar()
#define LL long long
int Xr;char Cr;
inline int  rd(){
	Xr=0;G();
	while(Cr<'0'||Cr>'9')G();
	while(Cr>='0'&&Cr<='9')Xr=(Xr<<1)+(Xr<<3)+Cr-'0',G();
	return Xr;
}
#define MAX_N 505
#define MAX_M 20005
int n,m;
int a[MAX_M];
int c[MAX_N],va[MAX_N];
int sum[MAX_M];
int dp[MAX_M];
int ans;

bool comp(int x,int y){
	return x>y;
}
int main(){
	m=rd(),n=rd();
	for(int i=1;i<=m;i++)a[i]=rd();
	sort(a+1,a+1+m,comp);
	for(int i=1;i<=m;i++)sum[i]=sum[i-1]+a[i]; 
	
	for(int i=1;i<=n;i++)c[i]=rd(),c[i]=min(m,c[i]),va[i]=rd();
	for(int i=1;i<=m;i++)dp[i]=99999999;
	for(int i=1;i<=n;i++){
		for(int j=m;j>=c[i];j--)
			dp[j]=min(dp[j],dp[j-c[i]]+va[i]);
		for(int j=m-1;j>=1;j--)dp[j]=min(dp[j],dp[j+1]);
	}
	for(int i=1;i<=m;i++)ans=max(sum[i]-dp[i],ans);
	cout<<ans<<endl;
}
```


------------

### 完结撒花~~~

这大概是我写过最艰难の题解了（~~因为种种原因交了11次，WA了8次~~）。

~~第二次抢占题解1楼。~~

---

### 题解 4：题解：AT_joi2014ho2 IOI 饅頭 (IOI Manju)

- 作者：__Mint__（UID 1371439）
- 发布时间：2025-12-13 09:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t1pe7rqk

简单背包，建议降黄。

考虑对盒子做背包，那么令 $dp_i$ 表示选中的盒子可以装 $i$ 个馒头时要的最小花费。直接背包转移即可。

因为选中的盒子可能可以装超过 $m$ 个馒头，所以我们要注意枚举范围。可以使用刷表法来转移，如下：

```cpp
memset(dp, 0x3f, sizeof dp);
dp[0] = 0;
for (int i = 1; i <= n; i++)
	for (int j = m; ~j; j--)
		dp[min(m, j + c[i])] = min(dp[min(m, j + c[i])], dp[j] + e[i]);
```

这样可以较方便地解决馒头总量的问题。

因为要使总利润最大，我们选 $i$ 个馒头时总是要贪心地选价格前 $i$ 大的馒头。所以我们把馒头价格从大到小排序，再做前缀和，可以高效求出前 $i$ 大的馒头的总价格。

最后答案为 $i$ 个馒头的总价格减去能装下 $i$ 个馒头的盒子的总价格的最大值，即为：
$$$
\max_{i=1}^m p_i - dp_i
$$$

其中 $p$ 为馒头价格前缀和数组。

时间复杂度 $O(nm)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
int p[10005];
int c[505], e[505];
int dp[10005];
int main()
{
	int m, n, ans = 0;
	cin >> m >> n;
	for (int i = 1; i <= m; i++)
		cin >> p[i];
	sort(p + 1, p + 1 + m, greater<int>());
	for (int i = 1; i <= m; i++)
		p[i] += p[i - 1];
	for (int i = 1; i <= n; i++)
		cin >> c[i] >> e[i];
	memset(dp, 0x3f, sizeof dp);
	dp[0] = 0;
	for (int i = 1; i <= n; i++)
		for (int j = m; ~j; j--)
			dp[min(m, j + c[i])] = min(dp[min(m, j + c[i])], dp[j] + e[i]);
	for (int i = 1; i <= m; i++)
		ans = max(ans, p[i] - dp[i]);
	cout << ans;
	return 0;
}
```

---

### 题解 5：题解：AT_joi2014ho2 IOI 饅頭 (IOI Manju)

- 作者：zhengwenbang（UID 1433239）
- 发布时间：2025-07-30 09:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3i5u75fo

## 前置知识
1. 基础背包dp问题         
2. sort排序              
3. 前缀和

大家应该都会吧

## 题意
给定 $m$ 个价格为 $F_i$ 的馒头，还有 $n$ 个价格为 $E_
i$ 可以装 $C_i$ 个馒头的箱子用来装馒头卖但不可以重复购买，求最大收益。

## 题目思路
由于题目说箱子不能重复购买，而且一共有 $m$ 个馒头和 $n$ 个箱子很容易就想到了01背包。

既然已经想到了用什么算法，那我们就想一想 $dp_i$ 的定义吧。$dp_i$ 表示装前 $i$ 个馒头所需的最小花费。由于第 $i$ 个箱子能装 $C_i$ 个馒头，所以状转就是
$$
dp_j=min(dp_j,dp_{j-c_i}+e_i)
$$
而初始化就是把 $dp$ 数组变成极大值，但 $dp_0$ 要设成0，因为装前0个馒头所需的最小花费。

 我们已经知道了状转，接下来的就简单了。首先这里会有~亿点点~贪心思路，把 $p$ 数组从大到小排序，在用一个 $qz$ 变量求前 $i$ 个馒头价格和，最后再用一个 $big$ 变量求最大收益，最大收益是用前 $i
$ 个馒头的价格和减去装前 $i$ 个馒头所需的最小值就是最大收益了。

那么就能写出下面的代码。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m,p[3000010],c[510],e[510],dp[3000010],sum,qz;
bool cmp(int a,int b){
    return a>b;
}
signed main(){
    cin>>m>>n;
    for (int i=1;i<=m;i++){
        cin>>p[i];
    }
    for (int i=1;i<=n;i++){
        cin>>c[i]>>e[i];
        sum+=c[i];
    }
    memset(dp,0x3f,sizeof(dp));
    dp[0]=0;
    for (int i=1;i<=n;i++){
        for (int j=min(sum,(int)100000);j>=c[i];j--){
            dp[j]=min(dp[j],dp[j-c[i]]+e[i]);
        }
    }
    sort(p+1,p+1+m,cmp);
    int big=0;
    for (int i=1;i<=min(sum,(int)100000);i++){
        qz+=p[i];
        big=max(big,qz-dp[i]);
    }
    cout<<big;
    return 0;
}
```

---

### 题解 6：题解：AT_joi2014ho2 IOI 饅頭 (IOI Manju)

- 作者：ElysiaTruE（UID 1655162）
- 发布时间：2026-03-17 18:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6g8alxvu

显然如果确定了可以卖的馒头个数 $k$，则一定是卖出价格前 $k$ 大的馒头最优。于是可以枚举 $k$，答案是这些 $k$ 对应的答案（卖出馒头的最大收益减去买盒子的最小价格）的最大值。

如何求买盒子的最小价格呢？这是一个 01 背包问题，$f_k$ 表示装 $k$ 个馒头所需盒子的最小价格，转移方程如下：

$$f_k=\min(f_k,f_{\max(0,k-C_j)}+E_j)$$

从大到小转移可以无后效性。

:::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
int a[10005],p[10005],f[10005];
int main(){
    int n,m;
    cin>>n>>m;
    memset(f,0x3f,sizeof(f));
    f[0]=0;
    for(int i=1;i<=n;i++)cin>>a[i];
    sort(a+1,a+n+1,greater<int>());
    for(int i=1;i<=n;i++)p[i]=p[i-1]+a[i];
    for(int i=1;i<=m;i++){
        int v,w;
        cin>>v>>w;
        for(int j=n;j>=0;j--)f[j]=min(f[j],f[max(0,j-v)]+w);
    }
    int ans=0;
    for(int i=0;i<=n;i++)ans=max(ans,p[i]-f[i]);
    cout<<ans<<'\n';
}
```
:::

---

### 题解 7：题解  IOI 饅頭 (IOI Manju)

- 作者：djh0314（UID 367575）
- 发布时间：2024-01-15 19:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yoebte1f

[**传送门**](https://www.luogu.com.cn/problem/AT_joi2014ho2)。

## 题意

有 $n$ 个物品，$m$ 个背包。第 $i$ 个物品的价值是 $P_i$，第 $j$ 个背包可以装 $C_i$ 个物品，但会消耗 $E_i$ 的价值。

背包不能重复买，问最多可以获得多少价值。

## 分析

首先一个简单的贪心，我们在购买背包后塞入物品，一定时从大往小塞，也就是说，我们可以先对物品从大到小排序并求前缀和。

其次，我们对购买背包进行求最小，显然，使用 01 背包即可，为了防止我们的可以塞的容量大于我们选取的物品，将数组后缀取最小即可。

~~~cpp
#include <bits/stdc++.h>
//#define int long long
using namespace std;
const int N = 2e4+5;
inline int read() {
	int x;
	scanf("%d",&x);
	return x;
}
int n, m,a[N],qzh[N],f[N];
signed main() {
//	freopen("bread.in","r",stdin);
//	freopen("bread.out","w",stdout);
	n=read(),m=read();
	for(int i=1; i<=n; ++i) a[i]=read();
	sort(a+1,a+n+1,greater<int >());
	for(int i=1; i<=n; ++i) qzh[i]=qzh[i-1]+a[i];
	memset(f,0x3f,sizeof f);
	f[0]=0;
	for(int i=1; i<=m; ++i) {
		int cnt=read(),val=read();
		for(int j=N-1; j>=cnt; --j) f[j]=min(f[j],f[j-cnt]+val);
	}
	for(int i=N-2; i; --i) f[i]=min(f[i],f[i+1]);
	int ans=0;
	for(int i=1; i<=n; ++i) ans=max(ans,qzh[i]-f[i]);
	cout<<ans<<endl;
	return 0;
}
~~~

---

### 题解 8：AT_joi2014ho2 题解

- 作者：shinzAnmono（UID 610557）
- 发布时间：2024-01-15 12:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nw84dw5m

考虑贪心思想，我们只需要把总价最大的馒头装上就行，关键的问题是装几个。

设 $f_i$ 表示可以正好装 $i$ 个馒头的盒子的最小价值。可以通过一遍 01 背包解决。

然后使用贪心，选择最大的 $i$ 个馒头装进盒子里即可。

有一个坑点在于可以使用大小 $>M$ 的盒子，所以我们让背包的大小为 $M+\max C_i$，然后统计答案即可。

```cpp
#include<iostream>
#include<algorithm>
const int sz=1e4+10;
const int inf=0x3fffffff;
int a[sz],f[sz<<1];
int main(){
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n,m;
    std::cin>>m>>n;
    for(int i=1;i<=m;i++)std::cin>>a[i];
    std::sort(a+1,a+m+1,std::greater<>());
    for(int i=1;i<=m;i++)a[i]+=a[i-1];
    for(int i=1;i<=m+10000;i++)f[i]=inf;
    for(int i=1,c,e;i<=n;i++){
        std::cin>>c>>e;
        for(int j=m+10000;j>=c;j--)
            f[j]=std::min(f[j],f[j-c]+e);
    }
    int ans=0;
    for(int i=1;i<=m+10000;i++){
        if(i<=m)ans=std::max(ans,a[i]-f[i]);
        else ans=std::max(ans,a[m]-f[i]);
    }
    std::cout<<ans<<"\n";
    return 0;
}
```

---

### 题解 9：AT_joi2014ho2

- 作者：princessyyx（UID 530186）
- 发布时间：2023-07-17 20:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mg86qlpg

## 解题思路
看题目，怎么看怎么都能想到背包。

但是暴力 01 背包时间复杂度为 $\Theta(n^2m)$，会超时。

## 优化
用贪心与前缀和优化掉一重循环。

直接设置状态 $dp_{i,j}$ 表示用前 $i$ 个包装盒装前 $j$ 个馒头的最大收益。

$A_i$ 表示前 $i$ 个馒头的卖价，易得状转：
```cpp
if(j<=bg[i].c) dp[i][j]=max(dp[i-1][j],a[j]-bg[i].e)
else dp[i][j]=max(dp[i-1][j],dp[i-1][j-bg[i].c]+a[j]-a[j-bg[i].c]-bg[i].e)
```

## 完整代码
码量不大，不建议直接文本比对。
```cpp
#include <iostream>
#include <bits/stl_algo.h>
using namespace std;
int n,m,ans;
int a[10005],dp[5002][10005];
struct jjfq{int c,e;}bg[5002];
int main(){
	cin >> m >> n;
	for (int i=1; i<=m; i++)
		cin >> a[i];
	sort(a+1,a+m+1,greater<int>());//贪心地从大到小排序 
	for (register int i=1; i<=m; i++) 
		a[i]+=a[i-1];//滚动前缀和 
	for (register int i=1; i<=n; i++)
		cin >> bg[i].c >> bg[i].e;
	for (register int i=1; i<=n; i++){
		for (register int j=1; j<=m; j++){
			if(j<=bg[i].c) dp[i][j]=max(dp[i-1][j],a[j]-bg[i].e);
			else dp[i][j]=max(dp[i-1][j],
				 dp[i-1][j-bg[i].c]+a[j]-a[j-bg[i].c]-bg[i].e);//状转 
			ans=max(ans,dp[i][j]);
		}
	}
	cout << ans << endl;//输出答案 
	return 0;
}
```

---

### 题解 10：AT_joi2014ho2 IOI 饅頭 (IOI Manju) 题解

- 作者：AbsMatt（UID 739274）
- 发布时间：2022-11-15 11:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e6ei8bv4

## [题目传送器](https://www.luogu.com.cn/problem/AT_joi2014ho2)
# 前言
由于个人习惯，后面的讲解和代码都会将输入的 $n$ 和 $m$ 调换。

# 题意

给定 $n$ 个馒头和 $m$ 个容器，第 $i$ 个容器可以装 $C_{i}$ 个馒头，价格为 $E_{i}$，第 $i$ 个馒头售价 $P_{i}$。每个馒头和容器只能使用一次，也可以不用。求总利润的最大值。

# 分析

本题很明显是使用 0/1 背包来做，但直接用 0/1 背包时间复杂度就是 $O(n^2m)$，肯定会超时。所以要用前缀和优化。

我们可以用倒叙来进行 0/1 背包，这样就就可以少一个维度。$dp_{i}$ 指前 $i$ 个包装需要的最少的价值，则 $dp_{i} = \min_{j=c_{i}}^{n} dp_{j-c[i]}+e_{i}$。

在进行 0/1 背包后先将 $P$ 数组从大到小排序， $ans=\max_{i=1}^{n}\sum_{j=1}^{i}-dp_{i}$，我们可以用前缀和将 $\sum_{j=1}^{i}$ 的 $O(n)$ 优化掉，最后的时间复杂度就是 $O(nm)$。

### 警醒后人：最后输出答案后一定要换行，否则过不了！

## AC Code
```cpp
#include<bits/stdc++.h>  // 开始了
using namespace std;
const int maxn=1e4+10;
int n,m,ans=0;
int p[maxn],c[maxn],e[maxn],dp[maxn];
bool cmp(int x,int y){return x>y;}
int main(){
	memset(dp,0x3f,sizeof(dp));  // 初始化
	dp[0]=0; // 一个都不取的花费最小值为0
	scanf("%d%d",&n,&m);// 输入
	for(int i=1;i<=n;i++)	scanf("%d",&p[i]);
	for(int i=1;i<=m;i++){
		scanf("%d%d",&c[i],&e[i]);
		c[i]=min(c[i],n);  // 最多装n个馒头
	}
	for(int i=1;i<=m;i++){  // 0/1 背包
		for(int j=n;j>=c[i];j--)	dp[j]=min(dp[j],dp[j-c[i]]+e[i]); 
		for(int j=n-1;j>0;j--)	dp[j]=min(dp[j],dp[j+1]);
	}
	sort(p+1,p+n+1,cmp);  // 从大到小排序
	int now=0;  // 前缀和
	for(int i=1;i<=n;i++){
		now+=p[i];
		ans=max(ans,now-dp[i]);
	}
	printf("%d\n",ans);  // 警醒后人：一定要打换行要不然过不了
  	return 0;  // 再见
}
```

---

