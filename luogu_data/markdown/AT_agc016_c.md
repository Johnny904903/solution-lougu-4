# AT_agc016_c [AGC016C] +/- Rectangle

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc016_c

## 题目描述

给定整数 $H$、$W$、$h$、$w$（$1 \leq h \leq H$，$1 \leq w \leq W$）。请判断是否存在一个满足以下所有条件的矩阵，并且如果存在，请构造出一个：

- 矩阵为 $H$ 行 $W$ 列。
- 矩阵中每个元素都是大于等于 $-10^9$ 且小于等于 $10^9$ 的整数。
- 矩阵中所有元素的和是正数。
- 无论从矩阵中选取哪个 $h$ 行 $w$ 列的子矩形，其包含的所有元素之和都为负数。

## 输入格式

输入从标准输入给出，格式如下：

> $H$ $W$ $h$ $w$

## 输出格式

如果不存在这样的矩阵，则输出 `No`。

如果存在，请先输出一行 `Yes`，接下来输出一个矩阵的一个构造方案。矩阵按如下格式输出，其中 $a_{ij}$ 表示矩阵的第 $i$ 行第 $j$ 列的元素。

> $a_{11}$ $...$ $a_{1W}$  
> $...$  
> $a_{H1}$ $...$ $a_{HW}$

## 样例

### 样例输入 #1

```text
3 3 2 2
```

### 样例输出 #1

```text
Yes
1 1 1
1 -4 1
1 1 1
```

### 样例输入 #2

```text
2 4 1 2
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
3 4 2 3
```

### 样例输出 #3

```text
Yes
2 -5 8 7
3 -5 -4 -5
2 1 -1 7
```

## 提示

### 限制

- $1 \leq h \leq H \leq 500$
- $1 \leq w \leq W \leq 500$

### 样例说明 1

矩阵所有元素的总和为 $4$，是正数。同时，所有可能取到的 $4$ 种 $2$ 行 $2$ 列的子矩形，其元素的和均为 $-1$，都是负数。
![bbdb651fa1f05996886da9f0c4d8090a.png](https://atcoder.jp/img/agc016/bbdb651fa1f05996886da9f0c4d8090a.png)

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解 AT2387 【+/- Rectangle】

- 作者：CYJian（UID 20782）
- 发布时间：2019-12-03 21:10
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/bx321xxw

## AGC 016 C

这题过于简单一黑题，建议降 1~2 级（虽然这题好像进了国集作业

首先贪心让 $x \bmod h = 0$ 以及 $y \bmod w = 0$ 的点 $(x, y)$ 变成 $-w \times h$ ，其他点填上 $1$ 好像是可行的。

但是有反例：

比如 H=1, W=3, h=1, w=2:

如果填

```plain
1 -2 1
```

那么显然和为 $0$，不合法（

那么如果我们改成： 符合上述要求的 $(x,y)$ 填 $-(k \times (w \times h - 1) + 1)$，而其他填上 $k$ 的话 $(k \ge 2)$ ，这就会变成：

```plain
k -(k+1) k
```

发现现在的和变成了 $k-1$ ！

那么我们就只需要随便钦定一个满足 $2 \leq k \leq \frac{10^9}{w \times h}$ 的 $k$ 就好了。（upd：看评论区说 $k$ 太小也会被卡，所以尽量选取比较大一点的 $k$ 应该就没事了） 

${\rm Code}$

```cpp
#include <bits/stdc++.h>

using namespace std;

int main() {
	int H, W, h, w, Swap = 0;
	cin >> H >> W >> h >> w;
	if(H % h == 0 && W % w == 0) {
		puts("No");
	} else {
		puts("Yes");
		int val = (h * w - 1) * 500 + 1;
		for(int i = 1; i <= H; i++) {
			for(int j = 1; j <= W; j++) {
				if(i % h == 0 && j % w == 0)
					printf("%d ", -val);
				else
					printf("500 ");
			}
			puts("");
		}
	}
	return 0;
}
```

---

### 题解 2：AT_agc016_c题解

- 作者：#SUSPENDED#（UID 590600）
- 发布时间：2023-03-18 13:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/wej9omre

[题目传送门](https://www.luogu.com.cn/problem/AT_agc016_c)。

由于作者个人习惯，所以下文中我们规定 $n=h,m=w$。

#### 思路

简单的构造题。

首先可以看出当 $n|H$ 且 $m|W$ 时，由于每个子矩阵的和为负数，那么整个矩阵绝对不存在和为正数的方案。

考虑贪心，让所有 $(i\times n,j\times m),(in\le H,jm\le W)$ 的格子填一个负数 $k$，其余格子填一个正数 $v$，令 $t=\lfloor \dfrac{H}{n}\rfloor\lfloor\dfrac{W}{m}\rfloor$，满足 $HWv-tv+tk>0$ 且 $tv-v+k<0$，注意 $|v|\le 10^9,|k|\le 10^9$，接下来只需要找到满足条件的 $k,v$ 即可。

#### CODe

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;
const ll Maxn=510,inf=1e9-1;
ll a[Maxn][Maxn],n,m,H,W;
int main(){
	scanf("%lld%lld%lld%lld",&H,&W,&n,&m);
	if(!(H%n)&&!(W%m)) return printf("No"),0;
	ll val=(n*m-1)*500+1;
	printf("Yes\n");
	for(ll i=1;i*n<=H;i++)
		for(ll j=1;j*m<=W;j++)
			a[i*n][j*m]=-1;
	for(ll i=1;i<=H;i++,puts(" "))
		for(ll j=1;j<=W;j++)
			printf("%lld ",a[i][j]?-val:500); 
	return 0;
}

```

---

### 题解 3：AGC016C题解

- 作者：Krimson（UID 206998）
- 发布时间：2021-03-19 20:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/0hre46az

首先给出结论：  
对于 $x \bmod w=0$ 和 $y\bmod h=0$ 的位置 $(x,y)$ ，填入一个 $-k\times(wh-1)-1$ 的元素，别的位置都填 $k$ ，其中 $k$ 是一个钦定的数   
根据最后的 $sum$ 来判断是否合法  


------------

以下是证明：  
首先是第一个条件，要满足任意 $w\times h$ 子矩阵为负  
构造出来的矩阵显然满足这个条件，如果不清楚可以手模一下样例  

第二个条件，整个矩阵的 $sum$ 为正数  
考虑最劣的情况，即 $n  \bmod w=0,m  \bmod h=0$  
这种情况下一定无解，因为可以将整个矩阵拆成若干个$w\times h$的矩阵，这些矩阵的 $sum$ 都要小于 $0$ ，所以总的 $sum$ 一定小于 $0$   

除去上面这种情况，最终的矩阵至少都会在一个恰好被分割的矩阵之外再拓展出一行或者一列  
也就是说只要满足$\lfloor \frac{n}{w} \rfloor\times\lfloor \frac{m}{h} \rfloor < \min(w,h) \times k$ ，构造出的矩阵一定合法  

$k$ 不要选太大，还要保证所有元素的绝对值不超过 $10^9$     

 _Code_
------------
```cpp
#include<bits/stdc++.h>
using namespace std;
#define il inline
#define ri register int
#define ll long long
#define ui unsigned int
il ll read(){
    bool f=true;ll x=0;
    register char ch=getchar();
    while(ch<'0'||ch>'9') {if(ch=='-') f=false;ch=getchar();}
    while(ch>='0'&&ch<='9') x=(x<<3)+(x<<1)+(ch^48),ch=getchar();
    if(f) return x;
    return ~(--x);
}
il int read(char *s){
    int len=0;
    register char ch=getchar();
    while(ch==' '||ch=='\n') ch=getchar();
    while(ch!=' '&&ch!='\n'&&ch!=EOF) s[++len]=ch,ch=getchar();
    return len;
}
il void write(const ll &x){if(x>9) write(x/10);putchar(x%10+'0');}
il void print(const ll &x) {x<0?putchar('-'),write(~(x-1)):write(x);putchar(' ');}
il ll max(const ll &a,const ll &b){return a>b?a:b;}
il ll min(const ll &a,const ll &b){return a<b?a:b;}
ll n,m,w,h,k;
const int MAXN=512;
ll a[MAXN][MAXN],sum;
int main(){
    n=read(),m=read(),w=read(),h=read();
    k=3000;
    for(ri i=1;i<=n;++i){
        for(ri j=1;j<=m;++j){
            if(!(i%w)&&!(j%h)) a[i][j]=-(w*h-1)*k-1;
            else a[i][j]=k;
            sum+=a[i][j];
        }
    }
    if(sum>0){
        puts("Yes");
        for(ri i=1;i<=n;++i){
            for(ri j=1;j<=m;++j) print(a[i][j]);
            puts("");
        }
    }
    else puts("No");
    return 0;
}
```

---

### 题解 4：今日水题（2/3）

- 作者：P8107（UID 390770）
- 发布时间：2023-04-30 22:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9rdvsl7b

首先考虑什么样的输入是无解的？样例 #2 给了我们一个提示：当 $h$ 整除 $H$ 且 $w$ 整除 $W$ 时无解。道理也很简单，满足上述条件时可以将整个矩阵完全分成若干个不交叉的子矩阵，然后这若干个子矩阵和均小于 $0$，而整个矩阵和又大于 $0$，无解。

然后呢别的情况就是有解的。我们考虑 $h$ 不整除 $H$ 的情况。$w$ 不整除 $W$ 时同理。

我们可以选取行号是 $h$ 的倍数的行，并把这些行叫做特殊行。将特殊行填满绝对值比较大的负数，其他行填绝对值较小的正数。此时每一个子矩阵必定包含一个特殊行。经过适当地选择所填的数可以满足每个子矩阵和均小于 $0$。

那么如何保证总和大于 $0$ 呢？这时就要用到 $h$ 不整除 $H$ 的性质。在最后若干行是没有特殊行的，这些行就可以把总和拉回来。

方案构造的矩阵可以只由两个数构成，一个数填在特殊行中，另一个数填在非特殊行中。

举一些例子：

`9 4 4 2`

```
 3   3   3   3
 3   3   3   3
 3   3   3   3
-10 -10 -10 -10
 3   3   3   3
 3   3   3   3
 3   3   3   3
-10 -10 -10 -10
 3   3   3   3
```

思考一下，为什么不能将 $3$ 换成 $2$，$-10$ 换成 $-7$？

为了避免这种情况，可以尽量的让绝对值都大一点。毕竟 $H,W$ 很小而值域很大。

具体实现方式可以参考程序。

```cpp
//AT_agc016_c
#include <bits/stdc++.h>
using namespace std;
 
const int N = 510;
int n, m, h, w;
 
int main(){
	scanf("%d%d%d%d", &n, &m, &h, &w);
	if((n%h==0) && (m%w==0)){
		puts("No");
		return 0;
	}
	puts("Yes");
	if(n % h == 0){
		int va = 100000;
		int vb = - 100000 * (w-1) - 1;
		for(int i = 1; i <= n; ++ i){
			for(int j = 1; j <= m; ++ j){
				if(j % w == 0){
					printf("%d ", vb);
				} else {
					printf("%d ", va);
				}
			}
			puts("");
		}
	} else {
		int va = 100000;
		int vb = - 100000 * (h-1) - 1;
		for(int i = 1; i <= n; ++ i){
			for(int j = 1; j <= m; ++ j){
				if(i % h == 0){
					printf("%d ", vb);
				} else {
					printf("%d ", va);
				}
			}
			puts("");
		}
	}
	return 0;
}
```

---

### 题解 5：AT2387 [AGC016C] +/- Rectangle 题解

- 作者：huangxianghui（UID 152648）
- 发布时间：2021-08-15 16:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7mu6tqxl

构造题，显然当 $A|a$ 且 $B|b$ 的时候无解。

令 $v=\lfloor\frac{10^9}{a \times b}\rfloor$ 。将初始所有位置都填入 $v$  ，则对于每个子矩阵，我们希望在其中能存在一个 $-v \times (a \times b-1)-1$ ，使得这个矩阵之和为负数。

实际上只需要把每个  $x|a$ 且 $y|b$ 的位置 $(x,y)$ 中的数改为这个数即可。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define f(i,a,b) for (ll i=a;i<=b;i++)
using namespace std;
const int maxn=510;
int A,B,a,b;
int s[maxn][maxn],v;
inline ll read()
{
	ll x=0,f=1;
	char c=getchar();
	while (c<'0' || c>'9')
	{
		if (c=='-') f=-1;
		c=getchar();
	}
	while (c>='0' && c<='9') x=(x<<3)+(x<<1)+(c^'0'),c=getchar();
	return x*f;
}
int main()
{
	A=read(),B=read(),a=read(),b=read();
	if (A%a || B%b)
	{
		printf("Yes\n"),v=1e9/a/b;
		f(i,1,A)
			f(j,1,B) s[i][j]=v;
		for (int i=a; i<=A; i+=a)
			for (int j=b; j<=B; j+=b) s[i][j]=-v*(a*b-1)-1;
		f(i,1,A)
		{
			f(j,1,B) printf("%d ",s[i][j]);
			printf("\n");
		}
	}
	else printf("No");
	return 0;
}
```

---

### 题解 6：题解 AT2387 【+/- Rectangle】

- 作者：和弦（UID 93598）
- 发布时间：2019-08-18 16:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pwx7r0sk

根据样例，最朴素的想法即为，给满足x mod h=0且y mod w=0的位置(x,y)标为−hw，其余的全部标为1,但是有反例
#### 于是见代码

```cpp
#include<cstdio>
const int MAXN=505;
 
int H,W,h,w;
int arr[MAXN][MAXN];
 
int main()
{
	scanf("%d%d%d%d",&H,&W,&h,&w);
	if(h==1&&w==1)
	{
		puts("No");
		return 0;
	}
	long long sum=0;
	int k=999999999/(h*w-1);
	{
		sum=0;
		for(int i=1;i<=H;i++)
			for(int j=1;j<=W;j++)
			{
				if(i%h==0&&j%w==0)
					arr[i][j]=-k*(h*w-1)-1;
				else
					arr[i][j]=k;
				sum+=arr[i][j];
			}
		if(sum>0)
		{
			puts("Yes");
			for(int i=1;i<=H;i++)
			{
				for(int j=1;j<=W;j++)
					printf("%d ",arr[i][j]);
				puts("");
			}
			return 0;
		}
	}
	puts("No");
	
	return 0;
}

```

---

