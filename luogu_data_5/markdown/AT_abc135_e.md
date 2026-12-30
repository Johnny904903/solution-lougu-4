# AT_abc135_e [ABC135E] Golf

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc135_e

## 题目描述

有一个无限扩展的二维格子。ジャンボ高橋君决定在这个格子上打高尔夫球。

球最初位于原点 $(0,\ 0)$，目标点是格子点（即坐标均为整数的点）$(X,\ Y)$。ジャンボ高橋君每打一杆，可以进行如下操作：

- 从当前球所在的位置，选择一个与当前位置的曼哈顿距离为 $K$ 的格子点，将球击到该点。

当球到达目标点时，游戏结束，所用的击球次数即为得分。ジャンボ高橋君希望用尽可能少的击球次数完成游戏。

请判断是否可以完成游戏。如果可以，请给出一种使得得分最小的击球方案。

曼哈顿距离的定义：对于两个坐标 $(x_1,\ y_1),\ (x_2,\ y_2)$，它们的曼哈顿距离为 $|x_1-x_2|+|y_1-y_2|$。

## 输入格式

输入通过标准输入给出，格式如下：

> $K$ $X$ $Y$

## 输出格式

如果无法完成游戏，输出 `-1`。

如果可以完成游戏，输出一种使得得分最小的击球方案，格式如下：

> $s$ $x_1$ $y_1$ $x_2$ $y_2$ $\cdots$ $x_s$ $y_s$

其中，$s$ 是最小得分，$(x_i,\ y_i)$ 表示第 $i$ 杆球击到的坐标。

## 样例

### 样例输入 #1

```text
11
-1 2
```

### 样例输出 #1

```text
3
7 4
2 10
-1 2
```

### 样例输入 #2

```text
4600
52 149
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
4
9 9
```

### 样例输出 #3

```text
5
1 3
4 2
4 6
6 8
9 9
```

## 提示

### 限制条件

- 所有输入均为整数。
- $1\leq K\leq 10^9$
- $-10^5\leq X,\ Y\leq 10^5$
- $(X,\ Y)\neq (0,\ 0)$

### 样例解释 1

- $(0,\ 0)$ 到 $(7,\ 4)$ 的曼哈顿距离为 $|0-7|+|0-4|=11$。
- $(7,\ 4)$ 到 $(2,\ 10)$ 的曼哈顿距离为 $|7-2|+|10-4|=11$。
- $(2,\ 10)$ 到 $(-1,\ 2)$ 的曼哈顿距离为 $|2-(-1)|+|10-2|=11$。
由此可见，这种击球方式是正确的。此外，不存在比 $3$ 杆更少的完成方法。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：AT4834 [ABC135E] Golf 题解

- 作者：蒟酱（UID 310818）
- 发布时间：2022-07-05 08:50
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/spt4ja2e

[一道](https://atcoder.jp/contests/abc135/tasks/abc135_e)~~还行的~~构造题。  
题目大意：一开始你在初始点 $(0,0)$，每次可以跳的曼哈顿距离为 $k$，输出抵达 $(x,y)$ 跳的最少次数并且输出方案。  
首先发现 $x$ 和 $y$ 可正可负，不如把 $x$ 和 $y$ 都取绝对值，在之后输出时携带符号输出即可。  
因为每次的操作相当于把 $k$ 瓜分成 $x$ 和 $y$。先考虑如果 $k$ 是奇数那么只能拆成奇数和偶数，可以通过调控 $k$ 的数量来构造答案。如果 $k$ 是偶数 $x+y$ 是偶数，只要把 $k$ 拆成两个偶数或者奇数也是能做到的。只有 $k$ 是偶数并且 $x+y$ 是奇数时无解。  
设答案为 $n$，在 $x$ 轴和 $y$ 轴上的正向移动距离为 $a$，反向移动距离为 $b$，那么 $x+y\le n\times k$ 且 $(n\times k-x-y)\mod2=0$，这个不好解，但是 $x$ 和 $y$ 值域不大所以直接枚举 $n$ 的值就行。$a+b=n\times k$，$a-b=x+y$ 解出 $a=\dfrac{n\times k+x+y}2$，$b=\dfrac{n\times k-x-y}2$。
那就直接考虑在前进时的 $3$ 个情况即可：（这里的 $b$ 会随着逆向移动的距离而减小）
- $b\gt k$，选择 $x$ 和 $y$ 里当前位置距离最终位置比较近的一个，逆向移动 $k$。
- $b\leq k$，选择 $x$ 和 $y$ 里当前位置距离最终位置比较近的一个，逆向移动 $b$，另一个移动 $k-b$。
- $b=0$，任意把 $x$ 和 $y$ 推进，最艰难的时候过去了，可以随便放保证了。

放个代码
```cpp
#include<iostream>
#include<cstdio>
#include<algorithm>
#include<cstring>
#include<cassert>
#define siz(x) int((x).size())
#define cauto const auto
#define all(x) x.begin(),x.end()
using std::cin;using std::cout;
using loli=long long;
using venti=__int128_t;
using pii=std::pair<int,int>;
int n=2,k,x,y;
signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	std::ios::sync_with_stdio(false);cin.tie(nullptr);
	cin>>k>>x>>y;
	int opx=x/abs(x),opy=y/abs(y);x*=opx,y*=opy;
	if(x+y==k)return cout<<"1\n"<<x*opx<<' '<<y*opy,0;
	if(k%2==0&&(x+y)%2==1)return cout<<"-1",0;
	for(;n*k<x+y||(n*k-x-y)%2;)n++;
	cout<<n<<'\n';
	int b=(n*k-x-y)/2;
	for(int nx=0,ny=0;n--;cout<<nx*opx<<' '<<ny*opy<<'\n')
		if(b){
			if(b>=k){if(x-nx<y-ny)nx-=k;else ny-=k;b-=k;}
			else{if(x-nx<y-ny)nx-=b,ny+=k-b;else ny-=b,nx+=k-b;b=0;}
		}else{if(nx<x){if(x-nx>=k)nx+=k;else ny+=k-x+nx,nx=x;}else ny+=k;}
	return 0;
}
```

---

### 题解 2：[ABC135E] Golf 题解

- 作者：DiDi123（UID 280604）
- 发布时间：2022-12-01 07:54
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nwr68br3

# 一、题意
给你一个无限大的二维直角坐标系，你每次可以到达一个曼哈顿距离为 $k$ 的点，求到达 $(x,y)$ 步数最少的方案。

# 二、分析
比较奇怪的做法qwq

首先判断一下无解的情况。可以发现只有当 $x+y$ 为奇数且 $k$ 为偶数时无解（一定要取绝对值，~~我因为这个被卡了好久~~）

首先我们可以在直角坐标系里把所有与原点曼哈顿距离为 $k$ 的点构成的图形画出来（以 $k=3$ 为例）：

![图片](https://cdn.luogu.com.cn/upload/image_hosting/bk6efwbk.png)

然后再从这个图形上再扩展一步：

![图片](https://cdn.luogu.com.cn/upload/image_hosting/pp1emaxc.png)

所以能发现所有走两步能到达的点构成一下这个图形：

![图片](https://cdn.luogu.com.cn/upload/image_hosting/8rfyx76i.png)

然后走三步就会得到一个更大的斜正方形，以此类推。

我们的想法就是先从原点扩展到离目标点最近的一个斜正方形，然后停止扩展，再由目标点扩展出来走一步得到的斜正方形，求出两个正方形的交点，然后跳到交点。

![图片](https://cdn.luogu.com.cn/upload/image_hosting/cbqi389i.png)

特别的，如果两个正方形的交点都非正点，那么我们要先找目标点正方形在原点正方形中的一个角，然后跳到那个角上，再缩小一圈原点正方形，继续跳，由于那个角在阴影中，所以下一回就肯定能找到交点了。

然后如果跳到了原点正方形的交点上，就直接跳回原点就行了。

还有一种情况是目标点在原点走一步正方形之内，这时候我们还是尝试着画两个正方形取交点，如果取不到，就从目标点跳到目标点正方形的一个角上，再继续跳。

# 三、代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define MAXN 1000001
typedef long long ll;
ll k,tx,ty,cnt;
ll dx[4]={-1,0,1,0},dy[4]={0,1,0,-1};
struct pos
{
	ll x,y;
}path[MAXN];
pos O;
ll dis(pos p,pos q)
{
	return abs(p.x-q.x)+abs(p.y-q.y);
}
ll dd(pos p)
{
	return dis(O,p);
}
pos make_pos(ll xx,ll yy)
{
	pos tp;
	tp.x=xx,tp.y=yy;
	return tp;
}
pos pres;
ll el;
bool conn(pos lx,pos ly,pos rx,pos ry,pos &ans)
{
	double k1=(ly.y-lx.y)/(ly.x-lx.x);
	double k2=(ry.y-rx.y)/(ry.x-rx.x);
	if(k1==k2) return false;
	double ax,ay;
	ax=(lx.x*k1-rx.x*k2+rx.y-lx.y)*1.0/(k1-k2);
	ay=lx.y+k1*(ax-lx.x);
	if(ax!=ll(ax) || ay!=ll(ay)) return false;
	if(dis(make_pos(ll(ax),ll(ay)),pres)>k) return false;
	if(dd(make_pos(ll(ax),ll(ay)))>el) return false;
	ans.x=ll(ax),ans.y=ll(ay);
	return true;
}
void get_path(pos p)
{
	if(p.x==0 && p.y==0) return;
	if(dd(p)==k)
	{
		path[++cnt].x=p.x,path[cnt].y=p.y;
		return;
	}
	if(dd(p)%k==0)
	{
		ll y=dd(p);
		for(ll i=0;i<4;i++)
			if(dd(make_pos(p.x+dx[i]*k,p.y+dy[i]*k))==y-k)
			{
				get_path(make_pos(p.x+dx[i]*k,p.y+dy[i]*k));
				path[++cnt].x=p.x,path[cnt].y=p.y;
				return;
			}
	}
	if(dd(p)<k)
	{
		pos tp;
		for(ll i=0;i<4;i++)
			for(ll j=0;j<4;j++)
			{
				pos lx=make_pos(p.x+dx[i]*k,p.y+dy[i]*k);
				pos ly=make_pos(p.x+dx[(i+1)%4]*k,p.y+dy[(i+1)%4]*k);
				pos rx=make_pos(dx[j]*k,dy[j]*k);
				pos ry=make_pos(dx[(j+1)%4]*k,dy[(j+1)%4]*k);
				pres=p;
				el=k;
				if(conn(lx,ly,rx,ry,tp))
				{
					get_path(tp);
					path[++cnt].x=p.x,path[cnt].y=p.y;
					return;
				}
			}
		for(ll i=0;i<4;i++)
			if(dd(make_pos(p.x+dx[i]*k,p.y+dy[i]*k))<=k)
			{
				get_path(make_pos(p.x+dx[i]*k,p.y+dy[i]*k));
				path[++cnt].x=p.x,path[cnt].y=p.y;
				return;
			}
	}
	ll len=dd(p)/k;
	pos tp;
	for(ll i=0;i<4;i++)
		for(ll j=0;j<4;j++)
		{
			pos lx=make_pos(p.x+dx[i]*k,p.y+dy[i]*k);
			pos ly=make_pos(p.x+dx[(i+1)%4]*k,p.y+dy[(i+1)%4]*k);
			pos rx=make_pos(dx[j]*len*k,dy[j]*len*k);
			pos ry=make_pos(dx[(j+1)%4]*len*k,dy[(j+1)%4]*len*k);
			pres=p;
			el=len*k;
			if(conn(lx,ly,rx,ry,tp))
			{
				get_path(tp);
				path[++cnt].x=p.x,path[cnt].y=p.y;
				return;
			}
		}
	for(ll i=0;i<4;i++)
		if(dd(make_pos(p.x+dx[i]*k,p.y+dy[i]*k))<=len*k)
		{
			get_path(make_pos(p.x+dx[i]*k,p.y+dy[i]*k));
			path[++cnt].x=p.x,path[cnt].y=p.y;
			return;
		}
}
int main()
{
	cin>>k>>tx>>ty;
	if(abs(tx+ty)%2==1 && k%2==0)
	{
		puts("-1");
		return 0;
	}
	O.x=0,O.y=0;
	get_path(make_pos(tx,ty));
	cout<<cnt<<endl;
	for(ll i=1;i<=cnt;i++)
		cout<<path[i].x<<' '<<path[i].y<<endl;
}
```

---

### 题解 3：题解：AT_abc135_e [ABC135E] Golf

- 作者：_32_qwq（UID 556362）
- 发布时间：2024-10-24 21:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3rsxdh3q

\* 2665，但是如果按照这个做法做的话，感觉不止这个难度。

不妨令 $x\gets|x|,y\gets|y|$，否则得到方案后可以对 $x$ 或 $y$ 取反得到 $-x$ 和 $-y$ 的情况。

不妨令 $x\le y$，否则得到方案后交换 $x,y$ 即可。

容易想到一种方案可以在某一次到的点 $(x_1,y_1)$ 变成 $(x_1+1,y_1-1)$，下一次到的点 $(x_2,y_2)$ 变成 $(x_2,y_2-2)$，因此如果我们能到一个点 $(x,y)$ 那么所有 $(x',y')$ 满足 $2\mid((x+y)-(x'+y'))$ 也是可以到的。

因此我们可以得到无解的判定条件：$2\nmid(x+y)$ 且 $2\mid k$，因为此时到的点都满足 $2\mid(x+y)$。

接下来考虑构造方案，虽然这个结论只是充分的，但是如果其它情况都有方案的话，那么它就是充要的了。

有一个显然的下界是 $T=\lceil\dfrac{K}{x+y}\rceil$，但是如果 $x+y<K$ 一次显然不行，所以有其它的下界，因此，我们需要对 $x+y$ 和 $K$ 的关系进行分类讨论。

- $x+y=K$

输入输出练习。

- $x+y<K$

显然需要至少两次。

不妨假设需要两次，设中间点为 $(a,b)(a>0,b>0)$，显然我们有 $a>x,b<y$，否则如果 $a<x,b<y$ 就有 $K=a+b<x+y$，与分讨的条件矛盾；如果 $a>x,b>y$ 有 $a-x+b-y<a+b=K$，第二次移动显然没有方案，所以只有 $a>x,b<y$ 才行。

$$\begin{cases}a+b=k\\a-x+y-b=k\end{cases}$$

解出来是 $a=\dfrac{2k+x-y}{2}$，$b$ 的话带到第一个里面解就行了。

注意到若 $2\nmid(x+y)$，$a$ 不为整数，这个做法会挂掉，此时至少需要 $3$ 次且 $2\nmid K$。

考虑调整法。

第一次我们先到 $(x,K-x)$，令 $\Delta=K-x-y$。

然后我们要调整到 $(x,y)$，
因为 $2\nmid K,2\nmid(x+y)$，所以 $2\mid\Delta$，可以考虑判断类似于判断无解的策略调整 $y$，即分成两步操作，在 $y$ 减小的同时使 $x$ 增大，第二次使 $x$ 减小，从而调控 $y$ 的减小量，具体流程即：

$(x,K-x)\to(x+K-\dfrac{\Delta}{2},K-x-\dfrac{\Delta}{2})\to(x,K-x-\Delta)$

次数正好为 $3$，即上文提到的答案至少的值。

- $x+y>K$

可以做类似与上面的调整法。

先把 $x$ 调整到目标值，然后再调整 $y$，得到 $(x,y')(y'\ge y)$，令 $\Delta=y'-y$。

若 $y'=y$，此时直接结束即可，容易发现，这个的判定条件是 $K\mid(x+y)$，此时显然正好取到这个下界。

注意到因为 $x\le y$，所以一定存在两个到达的点 $(x'',y'')$ 满足 $x''=x$。

因为 $y$ 开始调整时 $x$ 已经调整好了，所以证明的话可以可以考虑 $y$ 被调整的次数。

如果 $x\ge 2K$，那么 $y\ge 2K$，显然是被至少调整过两次的。

如果 $K<x<2K$，那么第二次调整后 $y$ 一定被调整到了，又因为 $y>x>K$ 所以一定有剩余，需要再调整一次。

如果 $x=K$ 因为 $K\nmid(x+y)$ 所以 $y>k$，那么 $y$ 一定被至少调整 $2$ 次。

如果 $x<K$ 那么第一次调整一定也调整了 $y$，又因为 $x+y>K$ 所以第一次调整完后一定有剩余，也需要再调整一次。

所以一定存在两个 $x''=x$，证毕。

因为是后调整的 $y$，所以最后两次到的点一定都是 $(x,*)$ 的形式，用类似的做法先让 $x\gets x+\dfrac{\Delta}{2}$，然后再让 $x\gets x-\dfrac{\Delta}{2}$，这样的话我们两次调整 $y$，每次减小 $\dfrac{\Delta}{2}$，每次位移量仍然是 $K$，是正确的。

这时我们没有增加任何一次调整次数，取到了下界 $T$，所以一定是最优的。

但是这样有一个问题，就是若 $2\nmid\Delta$，上述做法是错误的，发现此时一定有 $2\nmid K$。

那么我们调整得到 $(x,y')$ 后，再调整一次得到 $(x,y'+K)$，就能使 $2\mid\Delta$ 了。

但是这样会让我们取不到理想的下界 $T$，但是在最先判无解的时候已经提到过了，每轮到的点 $(X,Y)$，$X+Y$ 的奇偶性是定值，那么无论我们怎么调整都不会改变 $\Delta$ 的奇偶性，又因为 $2\nmid\Delta$，所以 $\Delta\ne 0$，从而 $T$ 次一定不行，需要 $T+1$ 次。

而我们刚才的做法只增加了一次即一共 $T+1$ 次，恰好取到了下界，所以是最优的！

---

