# AT_abc250_f [ABC250F] One Fourth

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc250_f

## 题目描述

ABC250 是高桥君为举办 ABC1000 而努力的一个具有纪念意义的回合，正好是 $1/4$。  
因此，高桥君买了一块披萨，打算吃掉尽可能接近 $1/4$ 的披萨来庆祝。

高桥君买的披萨是一个凸 $N$ 边形（$N \ge 4$），放在 $xy$ 平面上时，第 $i$ 个顶点的坐标为 $(X_i, Y_i)$。

高桥君打算按如下方式切披萨并食用：

- 首先，高桥君从披萨的顶点中选择两个不相邻的顶点，沿着经过这两个顶点的直线用刀切开，将披萨分成两块。
- 然后，从这两块中任选一块吃掉。

设高桥君买的披萨的面积的 $1/4$ 为 $a$，他吃掉的那块披萨的面积为 $b$，请你求出 $8 \times |a-b|$ 的最小可能值。可以证明，这个值总是整数。

## 输入格式

输入以如下格式从标准输入读入：

> $N$ $X_1$ $Y_1$ $X_2$ $Y_2$ $\dots$ $X_N$ $Y_N$

## 输出格式

请输出一个整数作为答案。

## 样例

### 样例输入 #1

```text
5
3 0
2 3
-1 3
-3 1
-1 -1
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
4
400000000 400000000
-400000000 400000000
-400000000 -400000000
400000000 -400000000
```

### 样例输出 #2

```text
1280000000000000000
```

### 样例输入 #3

```text
6
-816 222
-801 -757
-165 -411
733 131
835 711
-374 979
```

### 样例输出 #3

```text
157889
```

## 提示

## 限制条件

- 所有输入均为整数。
- $4 \le N \le 10^5$
- $|X_i|, |Y_i| \le 4 \times 10^8$
- 输入的顶点按逆时针顺序给出，且构成一个凸 $N$ 边形。

## 样例解释 1

假设沿着第 $3$ 个顶点和第 $5$ 个顶点连线切开披萨，并吃掉包含第 $4$ 个顶点的那一块。此时，$a = \frac{33}{2} \times \frac{1}{4} = \frac{33}{8}$，$b = 4$，$8 \times |a-b| = 1$，这是可能的最小值。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_abc250_f [ABC250F] One Fourth

- 作者：Gilbert1206（UID 1274525）
- 发布时间：2025-07-25 18:25
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/eqdx8x33

## 题解：AT_abc250_f [ABC250F] One Fourth

[题目传送门](https://www.luogu.com.cn/problem/AT_abc250_f)

## 题意

你有一个凸 $N$ 边形的披萨，现在你需要给披萨沿着披萨的两个点切开，选择一个部分吃掉，此时我们把吃掉的面积设为 $b$ 并把披萨的总面积设为 $a$。此时我们需要让 $8 \times |a \div 4 - b |$ 最小。

## 思路

这道题我们需要解决 $2$ 个问题：

1. 算出凸 $N$ 边形的披萨总面积。
2. 在哪两个点切下使得 $8 \times | a \div 4 - b |$ 最小。

解决第一个问题的关键是我们需要把这个凸 $N$ 边形分成多个三角形，此时我们需要知道三角形的面积公式 $\frac{1}{2} \times ((x_2-x_1) \times (y_3-y_1) - (y_2-y_1) \times (x_3 - x_1))$。

最困难的是解决第二个问题。我们可以设定一个开始的点为 $t$，因为文中描述了输入的顶点按逆时针顺序给出，且构成一个凸 $N$ 边形，所以我们知道再拿一个点 $p$ 从第 $1$ 个点开始走只要发现当两个点构成的一个图形的面积大于了 $a$ 的 $\frac{1}{4}$ 倍时我们就可以去计算当时的答案，此时我们会发现如果 $t$ 往后面走一个就会此时的面积就会减少，如果想让再次大于总面积的 $\frac{1}{4}$ 时，$p$ 就会往后走，则会出现单调性，则我们得知当 $t$ 枚举一圈就可以知道了答案。

你需要注意在判断的时候注意 $p$ 如果走到了最后一个点需要注意他可能走多圈，所以需要在代码中进行特判。还有在每次 $t$ 走一步的时候此时的面积需要减少。

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int a[233000],b[233000];
//          x1     y1     x2     y2     x3     y3
int cmp(int xl,int yl,int xx,int yy,int xp,int yp){
	return abs((xx-xl)*(yp-yl)-(yy-yl)*(xp-xl));
}//算三角形的面积
signed main(){
	int n;
	cin>>n;
	for(int i=0;i<n;i++){
		cin>>a[i]>>b[i];
	}
	int ans=0;
	for(int i=1;i<n;i++){
		ans+=cmp(a[0],b[0],a[i-1],b[i-1],a[i],b[i]);
	}//算出此时总面积
	int j=0,ank=0,na=9e18;//这需要开大点，要开9e18
	for(int i=0;i<n;i++){
		while(4*ank<ans){//当此时的答案还小于四分之一的总面积则 p 可以一直往下走
			j++;
			if(j>=n){
				j=0;
			}
			if(j==0){
				ank+=cmp(a[j],b[j],a[n-1],b[n-1],a[i],b[i]);
			}//特判
			else{
				ank+=cmp(a[j],b[j],a[j-1],b[j-1],a[i],b[i]);
			}
		}
		if(j==0){
			na=min(na,ans-4*(ank-cmp(a[j],b[j],a[n-1],b[n-1],a[i],b[i])));
		}//特判
		else{
			na=min(na,ans-4*(ank-cmp(a[j],b[j],a[j-1],b[j-1],a[i],b[i])));
		}
		na=min(4*ank-ans,na);//去记录当时最小答案
		ank-=cmp(a[i+1],b[i+1],a[i],b[i],a[j],b[j]);//每次走到另一个点需要减去。
	}
	cout<<na;
	return 0;
}
```

第一篇蓝题题解，求管理员通过。

---

### 题解 2：题解：AT_abc250_f [ABC250F] One Fourth

- 作者：leixinranYY（UID 1244772）
- 发布时间：2025-07-26 13:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/43an3t0o

## 前置知识
* 已知三角形三个顶点坐标的面积公式。
* 双指针优化。
## 思路
首先看到这道题，要我们分一个披萨，连接不相邻的两个顶点，将披萨分成两部分，吃掉其中一块，求最小的 $8\times|\frac{a}{4}-b|$。

因为 $N \le 10^5$ ，所以说我们无法暴力枚举每一个相不邻的顶点，考虑使用双指针优化。指针 $l$ 从顶点 $1$ 开始，$r$ 从顶点 $3$ 开始。每次如果较小的一半小于 $\frac{a}{4}$，那么 $r+1$，否则 $l+1$。每一次 $l+1$ 时，计算最小答案，最后输出即可。

**注意**：披萨的顶点是**一个圆**，所以每次 $r+1$ 时需要判断一下是否超过 $n$，超过即变为 $1$。

## AC 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+10;
struct node{
	int x,y;
}a[N];
int n,ans=9e18;
int gets(node d1,node d2,node d3)//计算面积 
{
	int xx=d1.x,yy=d1.y;
	int x2=d2.x,y2=d2.y;
	int x3=d3.x,y3=d3.y;
	return ((x2-xx)*(y3-yy)-(y2-yy)*(x3-xx));//返回两倍面积 
}
signed main()
{
	scanf("%lld",&n);
	for(int i=1;i<=n;i++)
		scanf("%lld%lld",&a[i].x,&a[i].y);
	int tots=0;
	for(int i=2;i<=n-1;i++)
		tots+=gets(a[1],a[i],a[i+1]);//计算总面积 
	int l=1,r=2,now=0,w;
	for(;l<=n;l++)
	{
		while(4ll*(now+(w=gets(a[l],a[r],a[(r+1>n?1:r+1)])))<tots)//不满足条件 
		{
			now+=w;
			if(r>=n)r=1;//坑人点 
			else r++;
		}
		ans=min(ans,min(abs(tots-now*4),abs(tots-(now+w)*4)));//取最小 
		int t;
		if(l>=n)t=1;
		else t=l+1;
		now-=gets(a[l],a[t],a[r]);
	}
	printf("%lld",ans);//完结散花 
	return 0;
}
``````
[AC 记录](https://atcoder.jp/contests/abc250/submissions/67882487)

---

### 题解 3：题解 [ABC250F] One Fourth

- 作者：Rnfmabj（UID 93707）
- 发布时间：2022-11-15 16:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e7qvorwo

## ABC250F

*2044

### 题意

给你一个凸包，你需要沿着对角线将其 ~~击而破之~~ 切成两部分，然后选择其中的一部分。设原凸包的面积是 $A$，你选择的部分是 $B$ ，你需要最小化 $8 × |A \div4-B|$。可以证明答案是一个整数。

凸包以顶点的形式给出，顶点按逆时针方向排列。

$N \le 10^5$

### 题解

直接运用旋转卡壳的思想，使用双指针。

枚举每一个起刀点 $p$，然后逆时针枚举落刀点 $q$ ，始终选取所切出的线段的左半平面。容易发现这样所得到的面积 $B$ 是随着 $q$ 的移动单调递增的。而当其超过了 $A ÷ 4$ 时显然接着枚举不会更新答案了，所以就可以只计算第一个大于 $A÷4$ 的 $q$（注意这里没必要移动 $q$ 了），然后跳过剩下的点。

那么当我们接着逆时针枚举 $p+1$ 的时候，我们就没必要重置之前的 $q$ 了。因为在固定 $q$ 的情况下，$p ← p+1$ 只会使得面积变小，不会超过 $A ÷ 4$，省去了前面的点，从而避免了重复枚举。然后接着向后枚举 $q$ 即可。

时间复杂度 $O(n)$ 。

---

### 题解 4：[ABC250F] One Fourth

- 作者：Symbolize（UID 672793）
- 发布时间：2023-11-02 16:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5oxtfa64

# $\tt{Solution}$
要最小化面积，又是个凸包，考虑旋转卡壳。系数不需要考虑，重点在于 $|\frac{a}{4}-b|$，不难发现，在一个切入点固定的情况下，当 $\frac{a}{4}<b$ 时，继续枚举是无意义的，而在 $\frac{a}{4}\geq b$ 这段时间内 $a$ 的值是单调递增的，所以便可以使用双指针维护，只要目前 $\frac{a}{4}\geq b$，就一直向后移，由于凸包也是一个环形的，所以要破环城链，各部分的面积可以预处理。

```cpp
#include<bits/stdc++.h>
#define int long long
#define pii pair<int,int>
#define x first
#define y second
#define rep1(i,l,r) for(int i=l;i<=r;i++)
#define rep2(i,l,r) for(int i=l;i>=r;i--)
#define debug() puts("----------")
const int N=2e5+10;
const int inf=0x3f3f3f3f3f3f3f3f;
const double pi=acos(-1);
using namespace std;
typedef complex<int> ci;
typedef complex<double> cd;
int n,x[N],y[N],ans=inf,s[N];
inline int read()
{
	int x=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9')
	{
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while(ch>='0'&&ch<='9')
	{
		x=(x<<1)+(x<<3)+(ch^48);
		ch=getchar();
	}
	return f*x;
}
int Cale(int i,int j){return x[i]*y[j]-x[j]*y[i];}
int Cut(int i,int j)
{
	if(i==j) return 0;
	return s[j]-s[i]-Cale(i,j);
}
signed main()
{
//	#ifndef ONLINE_JUDGE
//		freopen(".in","r",stdin);
//		freopen(".out","w",stdout);
//	#endif
	n=read();
	rep1(i,1,n)
	{
		x[i]=read();
		y[i]=read();
		x[i+n]=x[i];
		y[i+n]=y[i];
	}
	x[n<<1|1]=x[1];
	y[n<<1|1]=y[1];
	rep1(i,1,n<<1) s[i+1]=s[i]+Cale(i,i+1);
	int k=1;
	rep1(i,1,n)
	{
		k=max(k,i+2);
		while(k<=(n<<1)&&(Cut(i,k)<<2)<=s[n+1]) ++k;
		ans=min(ans,abs(s[n+1]-(Cut(i,k)<<2)));
		ans=min(ans,abs(s[n+1]-(Cut(i,k-1)<<2)));
	}
	cout<<ans<<endl;
	return 0;
}

```

---

