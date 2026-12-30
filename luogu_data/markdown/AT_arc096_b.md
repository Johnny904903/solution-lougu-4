# AT_arc096_b [ABC095D] Static Sushi

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc096_b

## 题目描述

日本料理店「停止寿司」是一家只有一个圆形吧台的简约餐厅。吧台的外周长度为 $C$ 米，顾客不能进入吧台内部。

中桥君进入餐厅，被带到吧台旁边。现在，吧台上放有 $N$ 贯寿司。其中第 $i$ 贯寿司位于从中桥君所在位置顺时针方向前进 $x_i$ 米处，具有 $v_i$ 千卡的营养价值。

中桥君可以自由地沿着吧台的外周行走。当他到达有寿司的位置时，可以吃掉该寿司并获得其营养价值（寿司会消失）。不过，行走时每走 $1$ 米会消耗 $1$ 千卡的能量。

当他觉得满意时，可以从任意位置离开餐厅（不必回到起始位置）。请问，在离开餐厅前，他最多可以净获得多少千卡的能量？也就是说，离开前所获得的总营养价值减去消耗的能量的最大值是多少？另外，餐厅内没有其他顾客，也不会有新的寿司被添加。中桥君体力充沛，无论消耗多少能量都不会饿死。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $C$  
> $x_1$ $v_1$  
> $x_2$ $v_2$  
> $\vdots$  
> $x_N$ $v_N$

## 输出格式

输出在离开餐厅前净获得的最大千卡能量 $c$。

## 样例

### 样例输入 #1

```text
3 20
2 80
9 120
16 1
```

### 样例输出 #1

```text
191
```

### 样例输入 #2

```text
3 20
2 80
9 1
16 120
```

### 样例输出 #2

```text
192
```

### 样例输入 #3

```text
1 100000000000000
50000000000000 1
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
15 10000000000
400000000 1000000000
800000000 1000000000
1900000000 1000000000
2400000000 1000000000
2900000000 1000000000
3300000000 1000000000
3700000000 1000000000
3800000000 1000000000
4000000000 1000000000
4100000000 1000000000
5200000000 1000000000
6600000000 1000000000
8000000000 1000000000
9300000000 1000000000
9700000000 1000000000
```

### 样例输出 #4

```text
6500000000
```

## 提示

## 限制条件

- $1 \leq N \leq 10^5$
- $2 \leq C \leq 10^{14}$
- $1 \leq x_1 < x_2 < \cdots < x_N < C$
- $1 \leq v_i \leq 10^9$
- 输入中的所有值均为整数。

## 部分分

- 对于 $N \leq 100$ 的测试点，满分为 $300$ 分。

## 样例解释 1

吧台外周为 $20$ 米，有 $3$ 贯寿司。中桥君从起点顺时针走 $2$ 米，可以吃到 $80$ 千卡的寿司。再顺时针走 $7$ 米，可以吃到 $120$ 千卡的寿司。此时离开餐厅，获得的总营养为 $200$ 千卡，消耗能量为 $9$ 千卡，净获得 $191$ 千卡，这是最大值。

## 样例解释 2

第 $2$ 贯和第 $3$ 贯寿司的位置互换。中桥君从起点顺时针走 $2$ 米，吃到 $80$ 千卡的寿司。此时改变方向，逆时针走 $6$ 米，吃到 $120$ 千卡的寿司。此时离开餐厅，获得的总营养为 $200$ 千卡，消耗能量为 $8$ 千卡，净获得 $192$ 千卡，这是最大值。

## 样例解释 3

唯一的寿司距离太远且营养价值低，因此应什么都不做直接离开。

## 样例解释 4

以上所有输入样例均包含在部分分的测试点中。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：AT_arc096_b 题解

- 作者：ikunTLE（UID 890515）
- 发布时间：2025-10-26 17:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ak9eb19v

### 思路

不难发现以下几个性质：

- 无论先往哪个方向走，都会沿着当前方向走，中途可能会折返向反方向走一段更远的距离。
- 离开时一定是吃完一个寿司马上离开，不会再走多余的步数。

先考虑考虑顺时针走，可以使用前缀和的思路，处理一步步走到点 $x_i$ 的价值：$p_i\gets p_{i-1}-(x_i-x_{i-1})+v_i$。同时令 $f_i=\max_{j=1}^i p_i$，表示走到 $x_i$ 之前的一个点能获得的最大价值。同理也可以处理逆时针的后缀和。

但是这种做法目前只能做到一个方向走到底的答案，答案也有可能是存在一个折返产生的。最简单的方法是破环成链：从原点定位下标 $N$，逆时针的后缀和下表从 $0$ 到 $N-1$，顺时针的前缀和从 $N+1$ 到 $2N$。

然后从左到右一次处理包含 $N-1$ 个点的区间贡献，注意这个贡献要减去两侧点到原点的较小距离。

### AC CODE

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int read(){int x=0;char f=1,ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}while(ch>='0'&&ch<='9')x=x*10+ch-'0',ch=getchar();return x*f;}
const int N=2e5+10;
struct node{
	int pos,val;
}a[N];
int p[N],f[N];
signed main(){
	int n=read(),c=read();
	for(int i=1;i<=n;++i){
		int pos=read(),val=read();
		a[i-1]={c-pos,val};
		a[n+i]={pos,val};
	}
	for(int i=n+1;i<=n*2;++i){
		p[i]=p[i-1]-(a[i].pos-a[i-1].pos)+a[i].val;
		f[i]=max(f[i-1],p[i]);
	}
	for(int i=n-1;i>=0;--i){
		p[i]=p[i+1]-(a[i].pos-a[i+1].pos)+a[i].val;
		f[i]=max(f[i+1],p[i]);
	}
	int res=0;
	for(int i=0;i<=n;++i)
		res=max(res,f[i]+f[n+i]-min(abs(a[i].pos),abs(a[n+i].pos)));
	printf("%lld\n",res);
	return 0;
}
```

---

### 题解 2：题解：AT_arc096_b [ABC095D] Static Sushi

- 作者：Helium_zyy（UID 995895）
- 发布时间：2024-07-15 22:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z0kv3uik

# 思路
这个人只有四种走法：
1. 顺时针走到 $i$ 点。
2. 逆时针走到 $i$ 点。
3. 逆时针走到 $i$ 点，再顺时针走到 $j$ 点。
4. 顺时针走到 $i$ 点，再逆时针走到 $j$ 点。

![](https://cdn.luogu.com.cn/upload/image_hosting/8kwjp5ww.png)

为什么呢？因为例如图 5 ，它的第三步是完全没有必要的，不仅没有摄取任何的热量还浪费热量，可以直接变为图 6 。总之，只需要考虑上述的四种可能。

![](https://cdn.luogu.com.cn/upload/image_hosting/adi8nif8.png)

第一、二种以通过前缀和轻易的用时间复杂度为 $O(N)$ 的代码解决，后两种如果既要枚举 $i$ ，又要枚举 $j$ ，就必须用时间复杂度为 $O(N^2)$ 的代码。而题目告诉我们 $1\le N\le 10^5$ ，也就是说，我们必须找到一个 $O(N)$ 的代码。这时候，我们可以创建一个前缀Max，用来表示从原点到某点的最大收益。
# 代码
```c
#include<stdio.h>
long long x[100010];//从原点到某点的顺时针距离
long long y[100010];//从原点到某点的逆时针距离
long long vs[100010];//顺时针的前缀和
long long vn[100010];//逆时针的前缀和
long long qs[100010];//顺时针的前缀Max
long long qn[100010];//逆时针的前缀Max
long long ans;
long long max(long long a,long long b){
	return (a>b)?a:b;
}
long long max5(long long a,long long b,long long c,long long d,long long e){//判断五个数中的最大值
	return max(a,max(b,max(c,max(d,e))));
}
int main(){
	long long n,c;
	scanf("%lld%lld",&n,&c);
	for(int i=1;i<=n;i++){
		long long v;
		scanf("%lld%lld",&x[i],&v);
		vs[i]=vs[i-1]+v;
		y[i]=c-x[i];
		qs[i]=max(qs[i-1],vs[i]-x[i]);
	}
	for(int i=n;i>=1;i--){
		vn[i]=vs[n]-vs[i-1];//用前缀和的性质直接计算逆时针的前缀和
		qn[i]=max(qn[i+1],vn[i]-y[i]);
	}
	for(int i=1;i<=n;i++){
		ans=max5(ans,
             vs[i]-x[i],
             vn[i]-y[i],
             vn[i]-2*y[i]+qs[i-1],
             vs[i]-2*x[i]+qn[i+1]);
          //第二、三个参数分别是一、二种情况，
          //四、五个参数是三、四种情况，
          //以参数四例，
          //用逆时针到i的前缀和减到两倍的到i的距离（走了两次），
          //再加上i-1的前缀Max（不能与i重合），
          //参数五也是类似的思想
	}
	printf("%lld",ans);
	return 0;
}
```
最后，提醒大家，记得开 long long。

---

### 题解 3：AT4118 题解

- 作者：_Imaginary_（UID 148507）
- 发布时间：2022-06-02 22:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kit0jmvi

[AT4118](https://www.luogu.com.cn/problem/AT4118)

先看一看[官方题解](https://img.atcoder.jp/arc096/editorial.pdf)在百度翻译后的[结果](https://www.luogu.com.cn/paste/1iq43yzf)：说实话我是没看懂……

注：下面将人名稍作改动

## Problem

有一张超级大的圆桌，周长为 $C$ 米。在圆桌的边缘，摆着 $N$ 盘菜。

一个人要绕着圆桌走，走路会消耗能量，吃菜会摄取能量。

问，最多可以净摄入多少热量，即摄取的热量减去消耗的热量，最大值为多少？

## Solution

我们可以发现，走的路线只有这样几种：

1. `原点->顺时针`

1. `原点->逆时针`

1. `原点->顺时针->原点->逆时针`

1. `原点->逆时针->原点->顺时针`

其中，前两个很好处理，直接枚举到哪一个点就行。

如果三和四也一样处理，显然至少是 $\Theta(n^2)$ 的，只能拿到 300 分。

但是，如果我们只枚举小明顺时针走到哪个点，那么我们求逆时针时只要这样处理就行：

- 预先处理好逆时针走到每一个点时，获得的热量减去失去的热量。

- 接下来，我们只要求一个区间内这个值的最大值就行

- 当然，对于操作 4，我们需要处理的是获得的热量减去失去的热量的两倍（因为走了两遍）。

具体的，当我们枚举到顺时针走到第 $p$ 个点时，我们就考虑 $[p+1,n]$ 这个区间求最大值就行。（注：这里是相对顺时针的标号）

关于静态最大值，我用了 ST 表，但事实上前缀最大值可以不用，白白多了个 $\log$。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=100005,LG=17;
int n;
ll C;
ll x[N],a[N],asum[N],atot[N];
ll init_val[N];
ll y[N],b[N],bsum[N];//distance of counterclockwise
/*----------------------------ST------------------------*/
struct ST{
	ll s[N][22];
	void init()
	{
		for(int i=1;i<=n;i++)
			s[i][0]=init_val[i];
		for(int j=1;j<=LG;j++)
			for(int i=1;i+(1<<j)<=n;i++)
				s[i][j]=max(s[i][j-1],s[i+(1<<(j-1))][j-1]);
	}
	ll query(int l,int r)
	{
		if(l>r) return 0ll;
		int k=(int)floor(log(r-l+1)/log(2));
		return max(max(s[l][k],s[r-(1<<k)+1][k]),0ll);
	}	
};
ST c1,c2;//c1: yuanduan-shun-yuandian-ni
//c2: yuandian-ni-yuandian-shun

/*++++++++++++++++++++++++ST++++++++++++++++++++++++++++++*/

int main()
{
	scanf("%d%lld",&n,&C);
	for(int i=1;i<=n;i++) 
	{
		scanf("%lld%lld",&x[i],&a[i]);
		y[n-i+1]=C-x[i];
		b[n-i+1]=a[i];
	}
	for(int i=1;i<=n;i++) bsum[i]=bsum[i-1]+b[i];
	for(int i=1;i<=n;i++) 
	{
		asum[i]=asum[i-1]+a[i];
		atot[i]=asum[i]-x[i];
	}
	for(int i=1;i<=n;i++)
		init_val[i]=bsum[i]-y[i];
	c1.init();
	for(int i=1;i<=n;i++)
		init_val[i]=bsum[i]-y[i]-y[i];
	c2.init();
	ll ans=0;
	for(int i=1;i<=n;i++) ans=max(ans,atot[i]);
	for(int i=1;i<=n;i++) ans=max(ans,bsum[i]-y[i]);
	ll ans1,ans2;
	for(int i=1;i<=n;i++)
	{
		ans1=c1.query(1,n-i)+asum[i]-x[i]-x[i];
		ans2=c2.query(1,n-i)+asum[i]-x[i];
		ans=max(ans,max(ans1,ans2));
	}
	printf("%lld",ans);
	return 0;
}

```

---

