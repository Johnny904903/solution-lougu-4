# AT_abc421_d [ABC421D] RLE Moving

- 难度：提高+/省选−（difficulty=4）
- 标签：模拟, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc421_d

## 题目描述

有一个无限大的网格。其中有一个格子被命名为格子 $ (0,0) $。

相对于格子 $ (0,0) $ 向下 $ r $ 格，向右 $ c $ 格的位置称为格子 $ (r,c) $。  
这里，“向下 $ r $ 格”表示当 $ r $ 为负时即为“向上 $ |r| $ 格”；“向右 $ c $ 格”表示当 $ c $ 为负时即为“向左 $ |c| $ 格”。

特别地，格子 $ (0,0) $ 周围的格子如下图所示：

![Figure](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc421_d/3d4b94b24421eb20cc989ab1f282f0c9cc75496b325ebb962d5a9580422f3d28.png)

一开始，Takahashi 站在格子 $ (R_t,C_t) $，Aoki 站在格子 $ (R_a,C_a) $。他们各自会根据长度为 $ N $ 仅包含 `U`、`D`、`L`、`R` 的字符串 $ S $ 和 $ T $ 移动 $ N $ 步。  
对于每一个 $ i $，Takahashi 和 Aoki 的第 $ i $ 步同时进行：若 $ S $ 的第 $ i $ 个字符为 `U`，则 Takahashi 向上一格，若为 `D` 则向下一格，`L` 表示向左一格，`R` 表示向右一格；Aoki 的移动方式与 $ T $ 的第 $ i $ 个字符类似。

请你求出在 $ N $ 次移动过程中，Takahashi 和 Aoki 在某一步移动结束后恰好位于同一个格子的次数。

由于 $ N $ 非常大，$ S $ 和 $ T $ 以如下形式给出：$ ((S'_1, A_1),\ldots,(S'_M,A_M)) $ 和 $ ((T'_1,B_1),\ldots,(T'_L,B_L)) $，其中 $ S $ 为“先连续 $ A_1 $ 次 $ S'_1 $，再连续 $ A_2 $ 次 $ S'_2 $，\dots，最后连续 $ A_M $ 次 $ S'_M $”拼接后的字符串，$ T $ 的描述方式类似。

## 输入格式

输入从标准输入读入，格式如下：

> $ R_t $   $ C_t $   $ R_a $ $ C_a $  
> $ N $   $ M $  $ L $  
> $ S'_1 $   $ A_1 $  
> $ \vdots $  
> $ S'_M $   $ A_M $  
> $ T'_1 $   $ B_1 $  
> $ \vdots $  
> $ T'_L $   $ B_L $

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
0 0 4 2
3 2 1
R 2
D 1
U 3
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
1000000000 1000000000 -1000000000 -1000000000
3000000000 3 3
L 1000000000
U 1000000000
U 1000000000
D 1000000000
R 1000000000
U 1000000000
```

### 样例输出 #2

```text
1000000001
```

### 样例输入 #3

```text
3 3 3 2
1 1 1
L 1
R 1
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
0 0 0 0
1 1 1
L 1
R 1
```

### 样例输出 #4

```text
0
```

## 提示

### 样例解释 1

在本样例中，$ S = $ `RRD`，$ T = $ `UUU`，移动过程如下：

- 初始时，Takahashi 位于格子 $ (0,0) $，Aoki 位于格子 $ (4,2) $。
- 第 $ 1 $ 步后，Takahashi 位于格子 $ (0,1) $，Aoki 位于格子 $ (3,2) $。
- 第 $ 2 $ 步后，Takahashi 位于格子 $ (0,2) $，Aoki 位于格子 $ (2,2) $。
- 第 $ 3 $ 步后，Takahashi 位于格子 $ (1,2) $，Aoki 位于格子 $ (1,2) $。

因此，Takahashi 和 Aoki 在移动结束后恰好位于同一格子的次数为 $ 1 $。

### 样例解释 2

从第 $ 2000000000 $ 步到第 $ 3000000000 $ 步，Takahashi 和 Aoki 在每次移动结束后都在同一格子，总共有 $ 1000000001 $ 次。

### 约束条件

- $ -10^9 \le R_t,C_t,R_a,C_a \le 10^9 $
- $ 1\le N \le 10^{14} $
- $ 1\le M,L \le 10^5 $
- 每个 $ S'_i $ 和 $ T'_i $ 均为 `U`、`D`、`L`、`R` 之一。
- $ 1 \le A_i,B_i \le 10^9 $
- $ A_1+\dots+A_M=B_1+\dots+B_L=N $
- 所有给定数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_abc421_d [ABC421D] RLE Moving

- 作者：zhangjizhi_zako（UID 723989）
- 发布时间：2026-05-29 09:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/0gliq2pf

神人大模拟。

今天 VP 的时候做到了这~~坨~~道题，写代码 + 调试用了 70 min，弘文了，写篇题解消消气。

---
## 分析
题目描述并不难，就是两人在网格上走，问你他们有多少次在同一时刻站在一个格子上。

但是这题的数据范围很大，不可能让你暴力去做。我们可以枚举一个人是第几次走，然后发现可以用双指针来维护。

也就是说，我们现在只需解决一个问题：不转向且移动距离相等的情况下，两人有多少次在同一时刻站在一个格子上。大分讨即可。

注：设 $(s_x,s_y)$ 为一条线段的起始点，$(e_x,e_y)$ 为一条线段的终点，则我们称呼 $s_x=e_x$ 的线段为横线，$s_y=e_y$ 的线段为竖线。两条线段分别称呼为 $a$ 和 $b$，两条线段长度为 $l$。

1. $a$ 为横线，$b$ 为横线。又分三种情况：
- 不在同一直线，答案为 $0$。
- 同一直线同向，只有完全重合时答案为 $l$，否则为 $0$。
- 同一直线异向，只有两线存在在网格上的中点，中点都在两条线之间时答案为 $1$，否则为 $0$。
2. $a$ 为横线，$b$ 为竖线。只有两线存在交点且两线的起点与两线交点的距离相同时答案为 $1$，否则为 $0$。
3. $a$ 为竖线，$b$ 为横线。与情况 $2$ 类似。
4. $a$ 为竖线，$b$ 为竖线。与情况 $1$ 类似。

## 实现细节
上文分讨的内容可以通过一个函数实现，为了方便，我还写了一个函数来判断点是否在线段内。还有，这题的移动我也写了两个函数来计算移动后的坐标。

注意起点是不记录在内的，判断是否在区间内时，若刚好在起点则判为不在区间内。

::::success[Code]
```cpp
#include<iostream>
#include<string>//直接万能头交会CE，因为似乎有敏感词
#define int long long
using namespace std;
const int N=1e6+10,INF=1e9+10,MOD=999911659;
int n,m,l,x1,y1,x2,y2;
int a[N][2],b[N][2];
string s;
bool in(int l,int mid,int r)//判断是否在线段内
{
	if(l<mid&&mid<=r) return 1;
	if(l>mid&&mid>=r) return 1;
	return 0;
}
int check(int sx1,int ex1,int sy1,int ey1,int sx2,int ex2,int sy2,int ey2)//统计答案
{
	if(sx1==ex1&&sx2==ex2)
	{
		if(sx1==sx2&&sy1==sy2&&ey1==ey2) return abs(sy1-ey1);
		else if(sx1==sx2&&((sy1+sy2)&1)==0&&in(sy1,((sy1+sy2)>>1),ey1)&&in(sy2,((sy1+sy2)>>1),ey2)) return 1;
		else return 0;
	}
	else if(sy1==ey1&&sy2==ey2)
	{
		if(sy1==sy2&&sx1==sx2&&ex1==ex2) return abs(sx1-ex1);
		else if(sy1==sy2&&((sx1+sx2)&1)==0&&in(sx1,((sx1+sx2)>>1),ex1)&&in(sx2,((sx1+sx2)>>1),ex2)) return 1;
		else return 0;
	}
	else if(sx1==ex1&&sy2==ey2)
	{
		if(abs(sy1-sy2)==abs(sx1-sx2)&&in(sy1,sy2,ey1)&&in(sx2,sx1,ex2)) return 1;
		return 0;
	}
	else
	{
		if(abs(sy1-sy2)==abs(sx1-sx2)&&in(sx1,sx2,ex1)&&in(sy2,sy1,ey2)) return 1;
		return 0;
	}
}
int cx(int x,int len,int fang)
{
	if(fang==4) return x+len;
	if(fang==2) return x-len;
	return x;
}
int cy(int y,int len,int fang)
{
	if(fang==1) return y+len;
	if(fang==3) return y-len;
	return y;
}//移动
signed main()
{
	cin>>x1>>y1>>x2>>y2;
	cin>>n>>m>>l;
	for(int i=1;i<=m;i++)
	{
		cin>>s;
		if(s[0]=='R') a[i][0]=1;
		if(s[0]=='U') a[i][0]=2;
		if(s[0]=='L') a[i][0]=3;
		if(s[0]=='D') a[i][0]=4;
		cin>>a[i][1];
	}
	for(int i=1;i<=l;i++)
	{
		cin>>s;
		if(s[0]=='R') b[i][0]=1;
		if(s[0]=='U') b[i][0]=2;
		if(s[0]=='L') b[i][0]=3;
		if(s[0]=='D') b[i][0]=4;
		cin>>b[i][1];
	}
	int zz=1;
	int res=0;
	for(int i=1;i<=m;i++)//双指针
	{
		while(1)
		{
			if(a[i][1]>b[zz][1])
			{
				int len=b[zz][1];
				res+=check(x1,cx(x1,len,a[i][0]),y1,cy(y1,len,a[i][0]),x2,cx(x2,len,b[zz][0]),y2,cy(y2,len,b[zz][0]));
				x1=cx(x1,len,a[i][0]);
				y1=cy(y1,len,a[i][0]);
				x2=cx(x2,len,b[zz][0]);
				y2=cy(y2,len,b[zz][0]);
				a[i][1]-=len;
				zz++;
			}
			else
			{
				int len=a[i][1];
				res+=check(x1,cx(x1,len,a[i][0]),y1,cy(y1,len,a[i][0]),x2,cx(x2,len,b[zz][0]),y2,cy(y2,len,b[zz][0]));
				x1=cx(x1,len,a[i][0]);
				y1=cy(y1,len,a[i][0]);
				x2=cx(x2,len,b[zz][0]);
				y2=cy(y2,len,b[zz][0]); 
				b[zz][1]-=len;
				if(b[zz][1]==0) zz++;
				break;
			}
		}
	}
	cout<<res<<'\n';
}
```
::::

---

### 题解 2：[ABC421D] RLE Moving 题解

- 作者：yinbe_swsgroitfh（UID 759152）
- 发布时间：2025-08-30 23:46
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qqjgrp8k

### 前言

赛时一小时，赛后一小时才 AC，难评。

## 题目

有一个网格图，位于 $r$ 单元格**下面**和 $c$ 单元格**右边**的单元格是 $(r,c)$（所以往上走是减 $1$，赛时就错在这里）。

一开始,高桥君和青木君分别位于 $(R_{t},C_{t})$ 和 $(R_{a},C_{a})$，两人分别按照字符串 $S$ 和 $T$ 进行 $n$ 次操作（字符串仅包含 $\text{U},\text{D},\text{L},\text{R}$ 分别表示上、下、左、右）。

请计算 $n$ 次移动中有几次移动移动后位于同一个单元格。

$S$ 和 $T$ 由 $m$ 段连续的相同字符组成。

### 数据范围

-   $-10^9 \leq R_t,C_t,R_a,C_a \leq 10^9$
-   $1\leq N \leq 10^{14}$
-   $1\leq M,L \leq 10^5$
-   $1 \leq A_i,B_i \leq 10^9$
-   $A_1+\dots+A_M=B_1+\dots+B_L=N$

## 思路

首先可以把区间断开，让 $S$ 和 $T$ 的操作区间相同，这里引用一下官方题解的图，如下图，我们把区间断开成第三行的 $5$ 段来解决，这样的时间复杂度是 $O(m+l)$。

![](https://cdn.luogu.com.cn/upload/image_hosting/ao2525dx.png)

核心代码：

```cpp
	long long st=1;
	int i=1,j=1;
	while(st<=n)
	{
		long long _end=min(suma[i],sumb[j]);
		long long dr=0,dc=0;
		if(sa[i]=='U')
			dr++;
		else if(sa[i]=='D')
			dr--;
		else if(sa[i]=='L')
			dc++;
		else
			dc--;
		if(sb[j]=='U')
			dr--;
		else if(sb[j]=='D')
			dr++;
		else if(sb[j]=='L')
			dc--;
		else
			dc++;
		all[++len]={dr,dc,st,_end};
		st=_end+1;
		if(st>suma[i])
			i++;
		if(st>sumb[j])
			j++;
	}
```

---

每一段的问题就转化成高桥君和青木君一开始在 $(r,c),(rr,cc)$，然后两个人一直往一个方向走，问有多少次移动后位于同一个单元格。

记一开始的偏移量 $\Delta r=rr-r,\Delta c=cc-c$，位于同一个单元格就相当于 $\Delta r=0$ 且 $\Delta c=0$，然后我们来考虑移动对偏移量的影响。

如果高桥君往上走，$r\leftarrow r-1$，那么 $\Delta r\leftarrow \Delta r+1$，往下走符号相反，如果往左走，$c\leftarrow c-1$，那么 $\Delta c\leftarrow \Delta c+1$，往右走符号相反。

如果青木君往上走，$r\leftarrow r-1$，那么 $\Delta r\leftarrow \Delta r-1$，往下走符号相反，如果往左走，$c\leftarrow c-1$，那么 $\Delta c\leftarrow \Delta c-1$，往右走符号相反。

以上证明显然，直接代入计算就可以证明。

所以我们就可以计算出两个人每进行完一次操作后偏移量的变化情况，假设一次操作后 $\Delta r$ 增加了 $dr$（注意 $dr$ 可以为负数）， $\Delta c$ 增加了 $dc$（注意 $dc$ 可以为负数），然后我们可以分类讨论：

- $dr=0$ 且 $dc=0$

此时只需要看偏移量是否为 $0$ 即可，如果是，那整段区间都符号要求。

核心代码：

```cpp
		if(dr==0&&dc==0)
		{
			if(deltar==0&&deltac==0)
				cnt=all[i].t-all[i].s+1;
		}
```

- $dr=0$ 或 $dc=0$

以 $dr=0$ 为例，如果 $\Delta r=0$ 且 $deltac\equiv 0\pmod {dr}$且 $\Delta r$ 与 $dr$ 不同号且操作次数小于区间长度才有可能符合，如果是答案加 $1$，$dc=0$ 同理。

核心代码：

```cpp
		else if(dr==0)
		{
			//_get(x) 返回 x 的符号，负数返回 -1，正数返回 1 
			if(deltar==0&&deltac%dc==0&&
			_get(deltac)!=_get(dc)&&
			abs(deltac/dc)>=1&&
			abs(deltac/dc)<=all[i].t-all[i].s+1)
				cnt=1;
		}
		else if(dc==0)
		{
			
			if(deltac==0&&deltar%dr==0&&
			_get(deltar)!=_get(dr)&&
			abs(deltar/dr)>=1&&
			abs(deltar/dr)<=all[i].t-all[i].s+1)
				cnt=1;
		}
```

- 其他情况

这样 $dr,dc$ 就都等于 $\pm 1$，判断 $\Delta r$ 与 $dr$、$\Delta c$ 与 $dc$ 是否异号，然后可以计算出 $\Delta r,\Delta c$ 到 $0$ 所需的操作次数，如果两者相等且小于区间长度，答案就加 $1$。

核心代码：

```cpp
		else
		{
		//_get(x) 返回 x 的符号，负数返回 -1，正数返回 1 
			long long needr=abs(deltar/dr);
			long long needc=abs(deltac/dc);
			if(needr==needc&&
			_get(deltar)!=_get(dr)&&
			_get(deltac)!=_get(dc)&&
			needr>=1&&needr<=all[i].t-all[i].s+1)
				cnt=1;
		}
```

## 全部代码

```cpp
#include<iostream>
#define _get(x) ((x<0)?-1:1)
using namespace std;
long long r,c,rr,cc,a[100005],b[100005],n,m,l,ans,len,suma[100005],sumb[100005];
char sa[100005],sb[100005];
struct path
{
	long long dr,dc,s,t;
}all[200005];
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>r>>c>>rr>>cc>>n>>m>>l;
	for(int i=1;i<=m;i++)
	{
		cin>>sa[i]>>a[i];
		suma[i]=suma[i-1]+a[i];
	}
	for(int i=1;i<=l;i++)
	{
		cin>>sb[i]>>b[i];
		sumb[i]=sumb[i-1]+b[i];
	}	
	long long st=1;
	int i=1,j=1;
	while(st<=n)
	{
		long long _end=min(suma[i],sumb[j]);
		long long dr=0,dc=0;
		if(sa[i]=='U')
			dr++;
		else if(sa[i]=='D')
			dr--;
		else if(sa[i]=='L')
			dc++;
		else
			dc--;
		if(sb[j]=='U')
			dr--;
		else if(sb[j]=='D')
			dr++;
		else if(sb[j]=='L')
			dc--;
		else
			dc++;
		all[++len]={dr,dc,st,_end};
		st=_end+1;
		if(st>suma[i])
			i++;
		if(st>sumb[j])
			j++;
	}
	long long deltar=rr-r,deltac=cc-c;
	for(int i=1;i<=len;i++)
	{
		long long dr=all[i].dr,dc=all[i].dc,cnt=0;
		if(dr==0&&dc==0)
		{
			if(deltar==0&&deltac==0)
				cnt=all[i].t-all[i].s+1;
		}
		else if(dr==0)
		{
			//_get(x) 返回 x 的符号，负数返回 -1，正数返回 1 
			if(deltar==0&&deltac%dc==0&&
			_get(deltac)!=_get(dc)&&
			abs(deltac/dc)>=1&&
			abs(deltac/dc)<=all[i].t-all[i].s+1)
				cnt=1;
		}
		else if(dc==0)
		{
			
			if(deltac==0&&deltar%dr==0&&
			_get(deltar)!=_get(dr)&&
			abs(deltar/dr)>=1&&
			abs(deltar/dr)<=all[i].t-all[i].s+1)
				cnt=1;
		}
		else
		{
		//_get(x) 返回 x 的符号，负数返回 -1，正数返回 1 
			long long needr=abs(deltar/dr);
			long long needc=abs(deltac/dc);
			if(needr==needc&&
			_get(deltar)!=_get(dr)&&
			_get(deltac)!=_get(dc)&&
			needr>=1&&needr<=all[i].t-all[i].s+1)
				cnt=1;
		}
		ans+=cnt;
		deltar+=dr*(all[i].t-all[i].s+1);
		deltac+=dc*(all[i].t-all[i].s+1);
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 3：题解：AT_abc421_d [ABC421D] RLE Moving

- 作者：Karmallis（UID 1760930）
- 发布时间：2025-12-13 15:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/dk2vapzp

C++ 区 Code Size #1 持有者（其实是很菜的时候喜欢写三目导致的）来水一下题解。

  ## 题意  

  高桥和青木在一张无限大的二维网格上移动。高桥的起点位于 $(R_t,C_t)$，青木的起点位于 $(R_a,C_a)$。他们各自拥有一个移动序列，用移动的方向和朝这个方向移动了多少步表示。每个人每个时间只会移动一步。

  求他们在移动过程中有多少步是重叠的。  

  ## 解法  

  很明显是一个巨型分讨模拟，但是我们不想做巨型分讨模拟，所以可以采用更简单的做法。  

  由于我们只想知道“高桥和青木之间离了多远”而不需要知道他们具体的位置，所以考虑换系，以高桥的位置作为原点，高桥自身的移动就等价于青木的反向移动。又由于我们只想知道他们是“什么时候开始见面的”，而从“没有见面”到“见面”之间的过程最多只能走 $\frac{|X_a-X_t|+|Y_a-Y_t|}{2}$ 步（两人都在走），因此可以将他们的行动按照他们之间曼哈顿距离的二分之一、高桥本轮剩下的步数、青木本轮剩下的步数之中的最小值进行暴力分段。可以证明，这样分段产生的新段和 $M$ 和 $L$ 是同量级的。  

  然后再模拟即可... 

  ## AC Code 

  ```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int N=1e5+9;
int xt,yt,xa,ya,n,m,l,pt,pa,x,y,cur,ct,t_s[N],a_s[N];
char t_o[N],a_o[N];
map<char,int> tx={{'R',1},{'L',-1}},ty={{'U',1},{'D',-1}}; //把字母映射为移动

signed main(){
	cin>>yt>>xt>>ya>>xa>>n>>m>>l;
	x=xt-xa; //由于写的时候很菜所以做了换系
	y=ya-yt;
	for(int i=0;i<m;i++) cin>>t_o[i]>>t_s[i];
	for(int i=0;i<l;i++) cin>>a_o[i]>>a_s[i];
	while(n){
		if(!t_s[pt]) pt++; //如果某人用光了本轮的步数则将其数组指针++
		if(!a_s[pa]) pa++;
		cur=(t_o[pt]==a_o[pa]||(!x&&!y)?min(t_s[pt],a_s[pa]):max(min({(abs(x)+abs(y))/2,t_s[pt],a_s[pa]}),1ll)); //计算本轮两人共同移动的步数，至少为 1 步
		x+=cur*(tx[t_o[pt]]-tx[a_o[pa]]); //移动 x 坐标差
		y+=cur*(ty[t_o[pt]]-ty[a_o[pa]]); //移动 y 坐标差
		if(!x&&!y) ct+=(t_o[pt]==a_o[pa]?cur:1); //方向不一致的话就只会重合一格
		t_s[pt]-=cur;
		a_s[pa]-=cur;
		n-=cur;
	}
	cout<<ct;
	return 0;
}
```

  ## 复杂度分析  

  时空均为 $O(M+L)$。

---

### 题解 4：题解：AT_abc421_d [ABC421D] RLE Moving

- 作者：lzdll（UID 925129）
- 发布时间：2025-09-20 22:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t9xfa8f5

## 前言

这场简直是 Fwb421，在开学前让我们尝到了学校的味道。

## 做法

首先，我们发现处理两个人的运动非常麻烦，所以我们可以换系。假设我们以高桥所在的 $(x_t,y_t)$为原点，那么青木初始时就在 $(x_a-x_t,y_a-y_t)$ 的位置上，如果青木走到 $(0,0)$ 则相遇。由于换了参考系，所以高桥的移动需要取反。

然后题目中的 $N$ 非常大，直接模拟肯定不可行。但注意到 $M$ 和 $L$ 都是 $10^5$ 的，所以我们可以把中间两人相对速度相等的部分压缩起来，这样就可以模拟运动了。

然后就是模拟运动的过程。假设 $x$ 和 $y$ 分别为两个方向上相对速度，$dx$ 和 $dy$ 表示这一部分开始前的坐标。$nx$ 和 $ny$ 表示这一部分运动完之后的坐标。则有以下三种情况：

+ $x=y=0$，此时只有 $nx=ny=0$ 时对答案有贡献，贡献为这一段的时间长度。

+ $x$，$y$ 中有一个为 $0$，另一个绝对值为 $2$。此时需要分类讨论。举个例子，假设 $x=0$，$y=2$。由于要经过原点，所以要同时满足 $dx=0$，$dy<0$，$ny>=0$，且 $dx$ 为偶数。（这里 $dx=0$ 极容易被忽略，我赛时调了将近半个小时。）除此之外还有三种 $x$ 和 $y$ 的取值情况。这一大类满足条件是贡献为 $1$，不满足条件时无贡献。


+ $|x|=|y|=1$，此时需要分类讨论 $dx$，$dy$，$nx$，$ny$ 的正负。由于经过原点才有贡献。所以 $(dx,dy)$，$(nx,ny)$ 在不同象限时，贡献为 $1$，否则无贡献。

## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define R(x) x=read()
using namespace std;
inline int read() {
	int x=0,y=1;
	char e=getchar();
	while(e<'0'||e>'9') {
		if(e=='-')y=-1;
		e=getchar();
	}
	while(e>='0'&&e<='9') {
		x=(x<<1)+(x<<3)+(e^'0');
		e=getchar();
	}
	return x*y;
}
int x,y,xx,yy;
int n,m1,m2;
struct node {
	int dx,dy;
	int s;
} a[200005],b[200005],c[200005];
signed main() {
	R(x),R(y),R(xx),R(yy);
	R(n),R(m1),R(m2);
	for(int i=1; i<=m1; ++i) {
		char e;
		cin>>e;
		int R(s);
		if(e=='U') a[i].dx=1;
		else if(e=='D') a[i].dx=-1;
		else if(e=='R') a[i].dy=-1;
		else a[i].dy=1;
		a[i].s=s;
	}
	for(int i=1; i<=m2; ++i) {
		char e;
		cin>>e;
		int R(s);
		if(e=='U') b[i].dx=-1;
		else if(e=='D') b[i].dx=1;
		else if(e=='R') b[i].dy=1;
		else b[i].dy=-1;
		b[i].s=s;
	}
	int i=1,j=1;
	int tot=0;
	while(i<=m1&&j<=m2) {
		++tot;
		c[tot].dx=a[i].dx+b[j].dx;
		c[tot].dy=a[i].dy+b[j].dy;
		c[tot].s=min(a[i].s,b[j].s);
		a[i].s-=c[tot].s;
		b[j].s-=c[tot].s;
		if(a[i].s==0)++i;
		if(b[j].s==0)++j;
	}
	int dx=xx-x,dy=yy-y,ans=0;
	for(int i=1; i<=tot; ++i) {
		int nx=dx+c[i].dx*c[i].s,ny=dy+c[i].dy*c[i].s;
		if(c[i].dx==0&&c[i].dy==0)
			if(dx==0&&dy==0)ans+=c[i].s;
		else if(c[i].dx==0&&c[i].dy==2) {
			if(dx==0&&dy<0&&dy%2==0&&ny>=0)++ans;
		} else if(c[i].dx==0&&c[i].dy==-2) {
			if(dx==0&&dy>0&&dy%2==0&&ny<=0)++ans;
		} else if(c[i].dx==2&&c[i].dy==0) {
			if(dy==0&&dx<0&&dx%2==0&&nx>=0)++ans;
		} else if(c[i].dx==-2&&c[i].dy==0) {
			if(dy==0&&dx>0&&dx%2==0&&nx<=0)++ans;
		} else if(c[i].dx==1&&c[i].dy==1) {
			if(dx<0&&nx>=0&&dx==dy)++ans;
		} else if(c[i].dx==1&&c[i].dy==-1) {
			if(dx<0&&nx>=0&&dx==-dy)++ans;
		} else if(c[i].dx==-1&&c[i].dy==-1) {
			if(dx>0&&dx==dy&&nx<=0)++ans;
		} else if(c[i].dx==-1&&c[i].dy==1) {
			if(dx>0&&dx==-dy&&nx<=0)++ans;
		}
		dx=nx,dy=ny;
	}
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 5：题解：AT_abc421_d [ABC421D] RLE Moving

- 作者：weifengzhaomi（UID 1476161）
- 发布时间：2025-09-16 21:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s6m73ctw

赛时最后三秒切掉！

~~为什么现在才写题解，因为我敢肯定题解不会满。~~

## 思路

我们拆解一下问题，题目要使得两个人的位置一样，那么可以转化成要使得两人的横坐标和纵坐标的差都是 $0$。

我们可以先一开始求出来两个人的横坐标和纵坐标的差，然后我们再用两个变量记录第一个人当前这一次的剩余移动次数和第二个人当前这一次的剩余移动次数。

然后我们同时遍历两个序列，看一下，求出两个人这一次移动一次位置差的变化的值，也用两个变量来存储，然后我们要分四种情况讨论：

1. 种是当前位置不变。

2. 是横坐标不变。

3. 是纵坐标不变。

4. 是横坐标和纵坐标都变了。

在这过程中，我们就要顺便更新答案，因为如果这一次可以移动到同一个位置，那么就只能移动到同一个位置一次而已，就是往同一个方向走，不可能多次经过同一个位置。

处理好了之后，我们就要更新位置差的变化，用刚刚的计算结果乘 $k$ 次来更新。但是这里的 $k$ 并不是走的次数，而是第一个人当前这一次的剩余移动次数和第二个人当前这一次的剩余移动次数的最小值。最后统一更新即可。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int rt,ct,ra,ca,n,m,l,a;
vector<tuple<int,int,int>> s,t;
char c;
signed main(){
    cin >> rt >> ct >> ra >> ca >> n >> m >> l;
    for (int i = 1;i <= m;i++){
        cin >> c >> a;
        if (c == 'U') s.emplace_back(-1,0,a);
        if (c == 'D') s.emplace_back(1,0,a);
        if (c == 'L') s.emplace_back(0,-1,a);
        if (c == 'R') s.emplace_back(0,1,a);
    }
    for (int i = 1;i <= l;i++){
        cin >> c >> a;
		if (c == 'U') t.emplace_back(-1,0,a);
        if (c == 'D') t.emplace_back(1,0,a);
		if (c == 'L') t.emplace_back(0,-1,a);
        if (c == 'R') t.emplace_back(0,1,a);
    }
    int ans = 0,dx = rt - ra,dy = ct - ca,i = 0,j = 0,sr = get<2>(s[0]),tr = get<2>(t[0]);
    while (i < m && j < l){
        int k = min(sr,tr);
        auto [x,y,_] = s[i];
        auto [xx,yy,__] = t[j];
        int xxx = x - xx,yyy = y - yy,x0 = dx,y0 = dy;
        if (xxx == 0 && yyy == 0){
            if (x0 == 0 && y0 == 0) ans += k;
        } else if (xxx == 0){
            if (x0 == 0 && (-y0) % yyy == 0){
                int tv = (-y0) / yyy;
                if (tv >= 1 && tv <= k) ans++;
            }
        } else if (yyy == 0){
            if (y0 == 0 && (-x0) % xxx == 0){
                int tv = (-x0) / xxx;
                if (tv >= 1 && tv <= k) ans++;
            }
        } else {
            bool ok1 = (-x0) % xxx == 0,ok2 = (-y0) % yyy == 0;
            if (ok1 && ok2){
                int tv = (-x0) / xxx,tu = (-y0) / yyy;
                if (tv == tu && tv >= 1 && tv <= k) ans++;
            }
        }
        dx += xxx * k,dy += yyy * k,sr -= k,tr -= k;
		if (!sr && ++i < m) sr = get<2>(s[i]);
        if (!tr && ++j < l) tr = get<2>(t[j]);
    }
    cout << ans << endl;
}
```

---

### 题解 6：题解：AT_abc421_d [ABC421D] RLE Moving

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2025-09-14 14:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k3hh8sj7

题目本意是神秘分类讨论，但可以用方程逃课。

首先为了方便处理，将两个人的移动的循环对齐。

比如 Takahashi 的 $S$ 输入 $5\space 2$，Aoki 的 $T$ 输入 $3\space 4$，

|对齐后|  $3$ | $3$  | $3$  | $2$  | $2$  |  $3$ |  $3$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Takahashi  | $5$  | $5$  | $5$  | $5$  | $5$  | $2$  | $2$  |
| Aoki  | $3$  | $3$  | $3$  | $4$  | $4$  | $4$  | $4$  |

则对齐为 $3\space 2\space 3$。

易知实际上 $S$ 和 $T$ 的前缀和就是划分的位置。

|对齐后|  $0$ |   |   | $3$  |   |  $5$ |   |$7$|
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Takahashi  | $0$  |   |   |   |   | $5$  |   |$7(=5+2)$
| Aoki  | $0$  |   |   | $3$  |   |   |   |$7(=3+4)$

直接对两个前缀和数组拼起来排序+去重。然后枚举对齐之后的数组，用双指针找到两个人当前移动的方向。
```cpp
for(ll i=1;i<=m;i++){
	scanf("%s%lld",sc[i],&a[i]);
	a[i]+=a[i-1],p[++f]=a[i];
}
for(ll i=1;i<=l;i++){
	scanf("%s%lld",sd[i],&b[i]);
	b[i]+=b[i-1],p[++f]=b[i];
}
sort(p+1,p+f+1);
f=unique(p+1,p+f+1)-p-1,m=l=1;//合并前缀和排序去重
for(ll i=1;i<=f;i++){
	if(a[m]<p[i]) m++; char c=sc[m][0];
	if(b[l]<p[i]) l++; char d=sd[l][0];//双指针
    //后面是具体计算
```
发现如果两人相遇，那么 $x$ 坐标和 $y$ 坐标在同一时间相等。为了避免大规模分类讨论，对于 $x$ 和 $y$ 分别考虑，记录一下两人现在的位置，分别解出 $x$ 相等和 $y$ 相等的时间判断即可。

判断也需要分讨，但很简单。需要考虑无解，唯一解或任意解的情况。计算要左开右闭以免算重。具体参考代码。
```cpp
ll e(ll x,ll y){//方程，-2表示无解，-1表示任意解
    //y表示未知数系数，x表示等号另一侧的常数
    if(!y) return x?-2:-1;
	return (x%y||x/y<=0)?-2:x/y;
}
```
```cpp
h['U'][0]=h['L'][1]=-1;//方程系数
h['D'][0]=h['R'][1]=1;
```
```cpp
ll ex=e(x1-x2,h[d][0]-h[c][0]);
ll ey=e(y1-y2,h[d][1]-h[c][1]);
x1+=g*h[c][0],y1+=g*h[c][1];//改变当前位置
x2+=g*h[d][0],y2+=g*h[d][1];
if(ex==-1&&ey==-1) s+=g;//小分讨
else if(ex>0&&ey>0)
s+=ex==ey&&ex<=g&&ey<=g;
else s+=ex>-2&&ey>-2&&ex<=g&&ey<=g;
```
[Submission](https://atcoder.jp/contests/abc421/submissions/68972054)

---

### 题解 7：[ABC421D] RLE Moving

- 作者：Alex_Wei（UID 123294）
- 发布时间：2025-09-08 18:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5w0t1wnf

### [ABC421D](https://atcoder.jp/contests/abc421/tasks/abc421_d)

转化成 $\mathcal{O}(M + L)$ 个两人移动方向不变的子问题。首先特判掉两人移动方向相同的情况。考虑到两人的曼哈顿距离是单谷的，所以三分检查是否存在曼哈顿距离为 $0$ 的情况。这个做法没有细节，也很好写。

时间 $\mathcal{O}((M + L)\log N)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr int N = 1e5 + 5;
ll a, b, c, d;
ll n, m, l, x[N], y[N];
char s[N], t[N];
void move(ll &a, ll &b, char dir, int st) {
  if(dir == 'U') a -= st;
  if(dir == 'D') a += st;
  if(dir == 'L') b -= st;
  if(dir == 'R') b += st;
}
int calc(char l, char r, int st) {
  if(l == r) {
    if(a == c && b == d) return st;
    return 0;
  }
  auto f = [&](int st) {
    ll aa = a, bb = b, cc = c, dd = d;
    move(aa, bb, l, st);
    move(cc, dd, r, st);
    return abs(aa - cc) + abs(bb - dd);
  };
  int L = 1, R = st;
  while(L + 3 < R) {
    int m1 = L + R >> 1, m2 = m1 + 1;
    if(f(m1) <= f(m2)) R = m2;
    else L = m1; 
  }
  for(int i = L; i <= R; i++) {
    if(f(i) == 0) return 1;
  }
  return 0;
}
int main() {
  cin >> a >> b >> c >> d;
  cin >> n >> m >> l;
  for(int i = 1; i <= m; i++) cin >> s[i] >> x[i];
  for(int i = 1; i <= l; i++) cin >> t[i] >> y[i];
  ll pm = 1, pl = 1, ans = 0;
  while(pm <= m) {
    int st = min(x[pm], y[pl]);
    x[pm] -= st, y[pl] -= st;
    ans += calc(s[pm], t[pl], st);
    move(a, b, s[pm], st);
    move(c, d, t[pl], st);
    if(!x[pm]) pm++;
    if(!y[pl]) pl++;
  }
  cout << ans << "\n";
  return 0;
}
```

当然也可以分类讨论做到线性。

---

### 题解 8：题解：[ABC421D] RLE Moving

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-08-31 09:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ydrjulbj

显然要先离散化，把时间统一。具体的：

1. 将每个时间戳扔到 vector 里边去。这题的时间戳就是前缀和。
2. 给 vector 排序并去重。
3. 用双指针记录当前两人分别指向原来的第几步。如果这一段移完高桥结束了一段，他的指针增加，青木的也一样。

这里去重推荐这么做：

```cpp
sort(vx.begin(), vx.end());
vx.erase(unique(vx.begin(), vx.end()), vx.end());
```

然后对每个时间段，设该段时间为 $T$：

- 如果两人在同一位置同一方向，答案加 $T$。
- 如果两人 X 坐标相等，Y 坐标的差是偶数且他们面对面，而且他们需要相遇的时间不超过 $T$，则答案加一。Y 坐标相等时同理。
- 如果两人能转角相遇，则有方程组：

（设 $dx_a, dy_a$ 分别为高桥 X、Y 坐标增加的，$dx_b, dy_b$ 同理。$(X_a,Y_a)$ 为当时高桥的坐标，$(X_b,Y_b)$ 同理。再设 $x$ 为行走 $x$ 次可相遇。）

$
\begin{cases}
  X_a+x\cdot dx_a = X_b+x\cdot dx_b \\
  Y_a+x\cdot dy_a = Y_b+x\cdot dy_b
\end{cases}
$

解得 $x=\frac{X_a-X_b}{dx_b-dx_a}=\frac{Y_a-Y_b}{dy_b-dy_a}$。

那么判一下 $bdx-adx$ 非 $0$，$0<\frac{Xa-Xb}{bdx-adx}\le T$ 就可以了。整除不用判的原因是 $bdx - adx$ 是 $0$ 已被判掉，$\pm1$ 不用判，$\pm2$ 了话 $\frac{Ya-Yb}{bdy-ady}=0$，也不用判。

对于 $\frac{Ya-Yb}{bdy-ady}$ 也这么判就可以了。如果均成立，答案加一。

然后就做完了。时间复杂度 $O((m+l)\log(m+l))$，瓶颈在于离散化。

[Submission](https://atcoder.jp/contests/abc421/submissions/68956978)

---

### 题解 9：题解：AT_abc421_d [ABC421D] RLE Moving

- 作者：WuMin4（UID 766913）
- 发布时间：2025-09-12 12:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oa08r9e4

## 思路

纯粹的恶心。

首先可以发现题目中给出的两人行动时间段不是同时的，因此为了方便计算，我们需要先将两人的行动时间段进行分割，保证对于一段时间两人的行动方向不会改变，如下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/rb3sy82f.png)

这一步可以通过存下两人行动时间段的末尾并排序，用两个指针维护实现。

由于 $L\le 10^5$，所以最劣情况两人行动时间段不重叠时处理后也最多只会出现 $2L$ 段时间段。

随后我们来处理接下来的问题，设 $(x,y),(x',y')$ 分别为两人的坐标，考虑进行分类讨论。

![](https://cdn.luogu.com.cn/upload/image_hosting/erabpo2u.png)

$x\neq x',y\neq y'$。

对于这一种情况，为了使两人相遇，需要满足以下三个条件：

1. $|x-x'|=|y-y'|$。

2. 两人走一步后距离变近。

3. 移动距离 $\ge |x-x'|$。

![](https://cdn.luogu.com.cn/upload/image_hosting/cwvmyqc8.png)

$x=x'$ 或 $y=y'$。

对于这一种情况，设间距为 $d$，为了使两人相遇，需要满足以下三个条件：

1. $d$ 为奇数（否则两人会直接换位而不会相遇）。

2. 两人走一步后距离变近。

3. 移动距离 $\ge \frac{d+1}{2}$。

![](https://cdn.luogu.com.cn/upload/image_hosting/64a2gszg.png)

当两人坐标完全相同且移动方向相同时，显然移动的距离即为相遇的次数。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
struct node{
	char c;
	int x;
}a[100005],b[100005];
struct node2{
	char c1,c2;
	int x;
};
vector<node2> t;
set<int> mv;
int n,m,nn,mm,p,s1,s2,ans;
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>n>>m>>nn>>mm;
	cin>>p;
	cin>>s1>>s2;
	for(int i=1;i<=s1;i++)
		cin>>a[i].c>>a[i].x,a[i].x+=a[i-1].x,mv.insert(a[i].x);
	for(int i=1;i<=s2;i++)
		cin>>b[i].c>>b[i].x,b[i].x+=b[i-1].x,mv.insert(b[i].x);
	int l1=1,l2=1,lst=0;
	for(int v:mv){
		if(a[l1].x==v&&b[l2].x==v){
			t.push_back({a[l1].c,b[l2].c,v-lst});
			l1++,l2++;
		}
		else if(a[l1].x==v){
			t.push_back({a[l1].c,b[l2].c,v-lst});
			l1++;
		}
		else{
			t.push_back({a[l1].c,b[l2].c,v-lst});
			l2++;
		}
		lst=v;
	}
	for(node2 v:t){
		int x=n,y=m,xx=nn,yy=mm;
		if(v.c1=='U') x--;
		if(v.c1=='D') x++;
		if(v.c1=='L') y--;
		if(v.c1=='R') y++;
		if(v.c2=='U') xx--;
		if(v.c2=='D') xx++;
		if(v.c2=='L') yy--;
		if(v.c2=='R') yy++;
		if(n==nn&&m==mm&&x==xx&&y==yy)
			ans+=v.x;
		else if(abs(n-nn)==abs(m-mm)&&abs(x-xx)==abs(y-yy)&&abs(x-xx)<abs(n-nn)&&v.x>=abs(n-nn))
			ans++;
		else if(n==nn&&x==xx&&abs(y-yy)<abs(m-mm)&&(int)(abs(m-mm))%2==0&&v.x>=abs(m-mm)/2)
			ans++;
		else if(m==mm&&y==yy&&abs(x-xx)<abs(n-nn)&&(int)(abs(n-nn))%2==0&&v.x>=abs(n-nn)/2)
			ans++;
		if(v.c1=='U') n-=v.x;
		if(v.c1=='D') n+=v.x;
		if(v.c1=='L') m-=v.x;
		if(v.c1=='R') m+=v.x;
		if(v.c2=='U') nn-=v.x;
		if(v.c2=='D') nn+=v.x;
		if(v.c2=='L') mm-=v.x;
		if(v.c2=='R') mm+=v.x;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 10：AT_abc421_d [ABC421D] RLE Moving

- 作者：N1tr0us_Acid（UID 780514）
- 发布时间：2025-08-30 21:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ne3grcom

只能说这个 D 难度不高，但是要点耐心。

赛时快速切了。

# $\texttt{solution}$
首先考虑逐秒模拟两人的行动，发现这样显然超时。

发现 $m$ 和 $l$ 并不大，所以可以一段一段的模拟，使用两个指针维护两人现在分别处于哪一段行动区间内。

怎么统计答案呢？

其实我们并不关心两人最初的坐标位置，只关心相对坐标差，那么我们可以计算两人所处的两段区间的行动方向对两人相对位置差的贡献，然后分类讨论即可，详见代码。
# $\texttt{Code}$
复杂度是显然不会超时的，分讨细节注意一下就行了。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define endl '\n'
int rt, ct, ra, ca;
int n, m, l;
typedef pair <char, int> pci;
typedef pair <int, int> pii;
vector <pci> s, t;
pii getsss(char c) { // 处理出每个方向对相对坐标差的贡献
	if(c == 'U') {
		return {-1, 0};
	}
	if(c == 'D') {
		return {1, 0};
	}
	if(c == 'L') {
		return {0, -1};
	}
	return {0, 1};
}
pii operator - (pii a, pii b) {
	pii c;
	c.first = a.first - b.first;
	c.second = a.second - b.second;
	return c;
}
int delr, delc;
int ans;
signed main(void) {
    ios :: sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> rt >> ct >> ra >> ca;
    cin >> n >> m >> l;
    s.push_back({'!', 0});
    t.push_back({'!', 0});
    for (int i = 1; i <= m; i ++) {
    	char c;
    	int k;
    	cin >> c >> k;
    	s.push_back({c, k});
    }
    for (int i = 1; i <= l; i ++) {
    	char c;
    	int k;
    	cin >> c >> k;
    	t.push_back({c, k});
    }
    int nows, nowt;
    nows = nowt = 1; // 两个指针维护当前所在段
    delr = rt - ra, delc = ct - ca; // 相对坐标差
    while (nows <= m && nowt <= l) {
    	int len = min(s[nows].second, t[nowt].second); // 取两段中长度较小的段，那么在这个长度为 len 的段内两人都不会改变行动方向
    	auto ways = getsss(s[nows].first), wayt = getsss(t[nowt].first);
    	auto del = ways - wayt;
    	int ndelr = del.first, ndelc = del.second; // 分别表示两人在一次行动内对相对横坐标差和相对纵坐标差的贡献
    	if(ndelr == 0 && ndelc == 0) { // 两人行动方向相同
    		if(delr == 0 && delc == 0) { // 两人原来就在同一个点上了，注意不要写成 delr + delc == 0，因为会有负数
    			ans += len; // 这一整段两人都在同一个格子上
    		}
    	}
    	else if(!ndelr) { // 两人横坐标差为零
    		if(!delr) { // 这一段中横坐标没有相对的变化
    			int invol = delc;
    			if(invol % ndelc == 0) { // 如果能够一步一步凑到 delc
    				int chu = invol / ndelc;
    				chu = -chu; // 因为是要补原来的坐标差，所以两者应当正负相反，可以直接 invol = -invol，会好理解一点
    				if(chu > 0 && chu <= len) ans ++; // 如果小于零就说明这一段只会让差距越来越大，大于 len 就无法在这个区间内实现，这里请读者思考一下
    			}
    		}
    	}
    	else if(!ndelc) { // 同上
    		if(!delc) {
    			int invol = delr;
    			if(invol % ndelr == 0) {
    				int chu = invol / ndelr;
    				chu = -chu;
    				if(chu > 0 && chu <= len) ans ++;
    			}
    		}
    	}
    	else { // 否则就是两个坐标同时凑
    		if(ndelc * delr == ndelr * delc) {
    			int invol1 = delr, invol2 = delc;
	    		if(invol1 % ndelr == 0 && invol2 % ndelc == 0) { // 必须都整除才行
	    			int chu = invol1 / ndelr;
	    			chu = -chu;
	    			if(chu > 0 && chu <= len) ans ++;
	    		}
    		}
    	}
    	delr += len * ndelr;
    	delc += len * ndelc; // 改变坐标差
    	s[nows].second -= len;
    	t[nowt].second -= len;
    	if(s[nows].second <= 0) nows ++; // 这一段走完了，移动指针
    	if(t[nowt].second <= 0) nowt ++;
    }
    cout << ans;
    return 0;
}
```

---

### 题解 11：AT_abc421_d 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-08-31 11:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/huobvl4f

ABC 什么时候开始出这么恶心的题了 /tuu

这是一道，特别恶心，细节巨多的模拟题，或者叫，分讨题。

为了让读者能够更深入的理解，并尽量避免细节错误，本篇题解的内容比较详细，希望你能够耐心阅读完全篇文章。

由于两个点一开始输入进来的长度是不一样的，每种方向走的步数也不一样，很混乱，不好依次模拟。

怎么办呢？可以考虑进行一定的切割，每次只以两个点中一个点的的某个区段的结尾作为当前考虑区段的结尾。简单来说，就是一个区间可以被切割成多个部分。

文字描述起来有些抽象，大家可以看看下面这幅图（Takahashi 和 Aoki 分别代表两个点）：

![](https://cdn.luogu.com.cn/upload/image_hosting/egcsv27j.png)

~~画得不好还请各位见谅哈。~~

也就是说将它们的切割点放在一起，然后排序去重后的结果。

显然不需要真的排序去重，利用之前考虑的区段的结尾位置以及当前枚举到的两个大区间的较小结尾可以计算出来。

接下来就是重点环节——判断两个点在给定位置给定方向同步走 $t$ 步时会相交多少次！

显然除了这两个点在走这 $t$ 步之前就在同一个位置的情况，最多也只会相交一次。

分三种情况考虑：
- 两点处于同一点。
- 两点处于同一线。
  - 这种情况又分为共竖线和共横线，这取决于两点是 $X$ 轴相同还是 $Y$ 轴相同。
- 两点不共点也不共线。
  - 即 $X_1 \not= X_2$ 且 $Y_1 \not= Y_2$ 的情况。

首先考虑共点情况。这种情况很简单，只需要判断一下两个点走的方向是否相同即可。如果方向相同，那么 $Sum$（即最终答案）就会加上这一次走的步数 $t$；否则两点就会往四处跑，不可能相交，$Sum$ 不改变。

接下来考虑共线情况。这种情况也比较简单，首先得按照点的布局方向判断两个点是不是面对面在跑。比方说在 $X_1 = X_2$ 且 $Y_1 > Y_2$ 的情况下，两点处于同一横线且点 $1$ 在点 $2$ 右边，那么点 $1$ 必须往左跑，而点 $2$ 必须往右跑，要不然不可能撞上。判断完方向就结束了吗？不，还必须保证这两点之间的距离为偶数才能让 $Sum$ 加上 $1$。为什么呢？因为在奇数的情况下，两人就会擦肩而过，而小数是不算入的。

最后就是最麻烦的情况啦！首先需要判断两个点的方位是正确的。我这里分了两步来判断。

首先用两个临时变量计算一下两个点分别的“朝向值”。具体来说，如果往左或右跑，“朝向值”就为 $0$，否则为 $1$。计算出两个点当前轮的“朝向值”之后，判断一下这两个值是否相等。如果相等，那么直接跳过好了，因为它们俩本身不共线，还走同样方位的是不可能相交的。

判断完上一步，我们就可以保证两个点的方向，有一个是往左或者往右，还有一个是往上或者往下。

接下来就是看它们走的具体方向是否与它们的位置关系相匹配了。比方说，点 $1$ 在点 $2$ 左边（即 $Y_1 < Y_2$），那么这两个点中，要么点 $1$ 往右走，要么点 $2$ 往左走。如果都不符合，那么肯定就凑不到一块儿了。再比方说，点 $1$ 在点 $2$ 下边（即 $X_1 > X_2$），那么这两个点中，要么点 $1$ 往上走，要么点 $2$ 往下走，如果都不符合，也凑不到一块儿。

那么就可以通过 $X_1$ 与 $X_2$ 之间的大小关系，以及 $Y_1$ 与 $Y_2$ 之间的大小关系，把所有不可能凑到一起的全部跳过。

到了现在，就只需要保证 $X$ 之差与 $Y$ 之差相等，并且可以走的步数不小于这个差距，就可以累加 $1$ 的答案了。

当然了，判断完加与不加答案之后，还有一步，那就是移动两个点啦！只要根据方向和步数加减 $X_1,Y_1,X_2,Y_2$ 即可，非常简单。

到了这里，本题就结束了。由于细节较多，题解中就不一一叙述了，具体的实现方案可以看看我的代码。为了让大家更好理解，我还在代码中加入了详细的注释，一定能让大家弄明白的！

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define pii pair<int,int>
#define fr first
#define se second
#define pb push_back
using namespace std;
const int N = 2e5+5;
struct node{
    LL tim;//tim 变量记录本轮移动步数
    char run;//run 变量记录移动方向
}Ha[N],Hb[N];//定义结构体存储两个点的移动信息
LL Xa,Ya,Xb,Yb,n,t1,t2,Sum,Last;
//Xa,Ya,Xb,Yb 分别表示题解中的 X1,Y1,X2,Y2
//n 与题目一致，t1 和 t2 分别表示题目中的 m 和 l
//Sum 记录最终答案，Last 表示上一个处理的时间区段的右端点
void Dong(LL &i,LL &j){
    //取了 i 和 j 的地址，方便修改它们的值
    LL p=Ha[i].run,q=Hb[j].run;
    //使用临时变量存储两个点当前的移动方向，节省码量
    LL tt=min(Ha[i].tim,Hb[j].tim)-Last;
    //根据传参计算当前需要移动的步数
    if(p=='L')Ya-=tt;if(p=='R')Ya+=tt;
    if(p=='U')Xa-=tt;if(p=='D')Xa+=tt;
    //对点 1 根据移动方向及步数进行移动
    if(q=='L')Yb-=tt;if(q=='R')Yb+=tt;
    if(q=='U')Xb-=tt;if(q=='D')Xb+=tt;
    //对点 2 根据移动方向及步数进行移动
    LL Mn=min(Ha[i].tim,Hb[j].tim);
    if(Ha[i].tim==Mn)i++;
    if(Hb[j].tim==Mn)j++;
    //根据两方结束时间中较小值进行迭代更新 i 和 j
    Last=Mn;return;//更新 Last 并返回
}
int main(){
    cin>>Xa>>Ya>>Xb>>Yb;
    cin>>n>>t1>>t2;//正常读入
    for(LL i=1;i<=t1;i++){
        cin>>Ha[i].run>>Ha[i].tim;
        Ha[i].tim+=Ha[i-1].tim;
    }//读入、存储并累加 tim 使其从本轮移动步数转化为前缀和模式
    for(LL i=1;i<=t2;i++){
        cin>>Hb[i].run>>Hb[i].tim;
        Hb[i].tim+=Hb[i-1].tim;
    }//同上
    for(LL i=1,j=1;i<=t1&&j<=t2;Dong(i,j)){//枚举区段
        //Dong(i,j) 用于移动两个点的位置，以及 i,j 的数值迭代
        char p=Ha[i].run,q=Hb[j].run;
        //使用临时变量存储两个点当前的移动方向，节省码量
        LL tt=min(Ha[i].tim,Hb[j].tim)-Last;
        //计算这一轮移动的步数
        if(Xa==Xb&&Ya==Yb){//共点情况
            if(p!=q)continue;//如果移动方向不同那么直接跳过
            Sum+=tt;continue;//加上这一轮移动的步数并跳过，避免进入之后的判断
        }
        if(Xa==Xb){//共线情况（共的是横线）
            if(Ya<Yb&&(p!='R'||q!='L'))continue;
            //如果点 1 在点 2 左边
            //但是点 1 没有往右走或者点 2 没有往左走
            //那么不可能撞上
            if(Ya>Yb&&(p!='L'||q!='R'))continue;
            //如果点 1 在点 2 右边
            //但是点 1 没有往左走或者点 2 没有往右走
            //那么不可能撞上
            if(abs(Ya-Yb)%2)continue;//距离非偶数，跳过
            if(tt*2>=abs(Ya-Yb))Sum++;//如果步数足够那么累加答案
            continue;//跳过，避免进入之后的判断
        }
        if(Ya==Yb){//共线情况（共的是竖线）
            if(p=='U'&&q!='D')continue;
            if(p=='D'&&q!='U')continue;
            if(Xa<Xb&&(p!='D'||q!='U'))continue;
            if(Xa>Xb&&(p!='U'||q!='D'))continue;
            if(abs(Xa-Xb)%2)continue;
            if(tt*2>=abs(Xa-Xb))Sum++;continue;
        }//与共横线情况类似，不多叙述
        LL xx=0,yy=0;
        if(p=='U'||p=='D')xx=1;
        if(q=='U'||q=='D')yy=1;
        //分别计算两个点的“朝向值”
        if(xx==yy)continue;//如果“朝向值”相等那么直接跳过
        if(Xa<Xb&&p!='D'&&q!='U')continue;
        //如果点 1 在点 2 上面但点 1 不往下且点 2 也不往上，撞不上，跳过
        if(Xa>Xb&&p!='U'&&q!='D')continue;
        //如果点 1 在点 2 下面但点 1 不往上且点 2 也不往下，撞不上，跳过
        if(Ya<Yb&&p!='R'&&q!='L')continue;
        //如果点 1 在点 2 左边但点 1 不往右且点 2 也不往左，撞不上，跳过
        if(Ya>Yb&&p!='L'&&q!='R')continue;
        //如果点 1 在点 2 右边但点 1 不往左且点 2 也不往右，撞不上，跳过
        if(abs(Xa-Xb)!=abs(Ya-Yb))continue;
        //如果 X 的距离差和 Y 的距离差不等，撞不上（会错开），跳过
        if(tt>=abs(Xa-Xb))Sum++;//如果步数够用，累加答案
    }
    cout<<Sum<<"\n";//输出
    return 0;
}
```

附一个 [AC 记录](https://atcoder.jp/contests/abc421/submissions/68959825)。

如果本篇题解对你有帮助的话，还麻烦你点一个小小的赞，真是太感谢了！

---

### 题解 12：题解：AT_abc421_d [ABC421D] RLE Moving

- 作者：hjyowl（UID 807041）
- 发布时间：2025-09-08 22:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/blriatpo

### 思路

注意到显然不可以直接模拟。

其实每个字符都只是一个偏移量。

我们令 $k$ 表示当前剩余段长度的最小值。

这 $k$ 步是固定的，可以一次直接算完。

这 $k$ 步里，两个人的移动方向都固定。

- 如果方向一样，那么当前位置重合的话，这 $k$ 步里每一步都会重合，直接加上 $k$ 就行。
- 如果方向不一样，就看当前位置差 $(\Delta x, \Delta y)$ 和方向差 $(v\_x, v\_y)$。要想在这 $k$ 步里碰上，需要存在一个步数 $s$，让

  $$\Delta x + s \cdot v_x = 0,\quad \Delta y + s \cdot v_y = 0$$

  成立。

根据方向差的情况，可以分三种讨论：

1. 一维差为零，另一维能整除并且步数在 $[1,k]$，就能碰上。
2. 两维都不零，要保证横纵步数一样，而且在 $[1,k]$，才能碰上。
3. 两维都零，也就是方向一样，如果当前位置一样，那就连续 $k$ 步都碰上。

处理完这一段后，把两个人的位置按方向乘以 $k$ 更新，然后减少段剩余长度，用完就换下一段。

不断这样处理下去，直到所有段都算完，就能得到总的重合次数。

这个方法就是利用了连续重复段的特性，不用一格一格模拟，也能高效算出来。

然后就做完了。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
namespace hjyowl {
const long long N = 1000010;
long long A, B, C, D;
long long n;
int m, l;
pair<char, int> s[N], t[N];
long long main() {
    cin >> A >> B >> C >> D >> n >> m >> l;
    for (int i = 1; i <= m; i++) {
        cin >> s[i].first >> s[i].second;
    }
    for (int i = 1; i <= l; i++) {
        cin >> t[i].first >> t[i].second;
    }
    long long res = 0;
    int i = 1, j = 1;
    while (i <= m && j <= l) {
        int ccf = min(s[i].second, t[j].second);
        int dx1 = 0, dy1 = 0;
        if (s[i].first == 'U') {
            dx1 = -1;
        }
        if (s[i].first == 'D') {
            dx1 = 1;
        }
        if (s[i].first == 'L') {
            dy1 = -1;
        }
        if (s[i].first == 'R') {
            dy1 = 1;
        }
        int dx2 = 0, dy2 = 0;
        if (t[j].first == 'U') {
            dx2 = -1;
        }
        if (t[j].first == 'D') {
            dx2 = 1;
        }
        if (t[j].first == 'L') {
            dy2 = -1;
        }
        if (t[j].first == 'R') {
            dy2 = 1;
        }
        long long cnt = 0;
        if (dx1 == dx2 && dy1 == dy2) {
            if (A == C && B == D) {
                cnt = ccf;
            }
        } else {
            long long aa = dx1 - dx2;
            long long bb = dy1 - dy2;
            if (aa == 0 && (C - A) == 0) {
                if (bb != 0 && (D - B) % bb == 0) {
                    long long k = (D - B) / bb;
                    if (k >= 1 && k <= ccf) {
                        cnt = 1;
                    }
                }
            } else if (bb == 0 && (D - B) == 0) {
                if (aa != 0 && (C - A) % aa == 0) {
                    long long k = (C - A) / aa;
                    if (k >= 1 && k <= ccf) {
                        cnt = 1;
                    }
                }
            } else if (aa != 0 && bb != 0) {
                if ((C - A) % aa == 0 && (D - B) % bb == 0) {
                    long long k1 = (C - A) / aa;
                    long long k2 = (D - B) / bb;
                    if (k1 == k2 && k1 >= 1 && k1 <= ccf) {
                        cnt = 1;
                    }
                }
            }
        }
        res += cnt;
        A += (long long)ccf * dx1;
        B += (long long)ccf * dy1;
        C += (long long)ccf * dx2;
        D += (long long)ccf * dy2;
        s[i].second -= ccf;
        t[j].second -= ccf;
        if (s[i].second == 0) {
            i++;
        }
        if (t[j].second == 0) {
            j++;
        }
    }
    cout << res << endl;
    return 0;
}
}  // namespace hjyowl
int main() { return hjyowl::main(); }
```

---

### 题解 13：题解：AT_abc421_d [ABC421D] RLE Moving

- 作者：tinalu（UID 1436220）
- 发布时间：2025-09-08 16:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xnqvpm5t

## 题目思路
码力题。直接模拟！

如何遍历路线？我们可以直接双指针扫一遍两个人的路线，以高桥的路线为基准（就是不把 $a_i$ 拆开），通过拆开 $b_i$ 使得在第 $i\in[1,m]$ 轮循环结束时，两人的行动次数相同。听不懂？看样例！

以样例 1 为例。
高桥的路线：
```
R 2
D 1
```
青木的路线：
```
U 3
```
看高桥的第一步：```R 2```；青木的第一步：```U 3```。走的步数不相同！于是我们可以把青木的第一步拆成两步：
```
U 2
U 1
```
这样就可以和高桥的第一步对上了。然后第二步也就一样了。注意，这里每次拆的时候只需要满足当前，不需要考虑这样拆对之后的影响。

但是如何计算两人相遇次数？分类讨论 qwq。

设高桥当前的位置是 $(R_t,C_t)$，青木当前的位置是 $(R_a,C_a)$，当前两人要一起走 $d$ 步，高桥前进方向为 $x$，青木的前进方向为 $y$。
1. 如果 $x=y$，则若 $(R_t,C_t)=(R_a,C_a)$，$ans\gets{ans}+d$。
2. 如果两人背向而行，不相遇。
3. 如果两人运动图像成发散状，不相遇。
4. 如果两人相向而行，则若两人在移动方向的同一直线上且两人距离为偶数（如果为奇数就错开了）且两人距离小于等于 $2d$，$ans\gets{ans}+1$。
5. 如果两人运动轨迹成直角（如一个向左一个向上）且不是发散的，假设两人在点 $P$ 相遇，若点 $P$ 存在，当且仅当两人与 $P$ 点的距离相同，且该距离小于等于 $d$，$ans\gets{ans}+1$。

如果看不懂就结合代码理解一下吧 qwq。

## 代码：
```
#include <bits/stdc++.h>

using namespace std;

#define fi first
#define se second

typedef long long ll;
// 开 long long！！！！

const int N = (int)1e5 + 11;
ll rt, ct, ra, ca, n, a[N], b[N], ans;
int m, l;
string s[N], t[N];
map<string, pair<int, int>> v;

// move_ 函数记录相遇次数
// 移动长度为 d，方向为 x 和 y
inline void move_(ll d, string x, string y) {
	ll p, q;// p，q 是为了方便后面计算
	if (x == "D" && y == "U")// 上下方向
		p = ct - ca, q = ra - rt;
	else if (x == "U" && y == "D")// 上下方向
		p = ct - ca, q = rt - ra;
	else if (x == "R" && y == "L")// 左右方向
		p = ra - rt, q = ca - ct;
	else if (x == "L" && y == "R")// 左右方向
		p = ra - rt, q = ct - ca;
	else {
		if (x == y) {// 同向
			if (ct == ca && rt == ra)
				ans += d;
		} else if (abs(rt - ra) == abs(ct - ca) && rt != ra && abs(rt - ra) <= d) {// 直角 注意判断是否发散
			p = ct - ca, q = rt - ra;
			if (p > 0 && q < 0) {
				if (x == "L" && y == "U" || x == "D" && y == "R")
					++ans;
			} else if (p < 0 && q > 0) {
				if (x == "R" && y == "D" || x == "U" && y == "L")
					++ans;
			} else if (p < 0 && q < 0) {
				if (x == "R" && y == "U" || x == "D" && y == "L")
					++ans;
			} else {
				if (x == "U" && y == "R" || x == "L" && y == "D")
					++ans;
			}
		}
		rt += v[x].fi * d, ct += v[x].se * d;
		ra += v[y].fi * d, ca += v[y].se * d;// 更新两人位置
		return;
	}
	if (!p && q > 0 && !(q & 1) && (q >> 1) <= d)
		++ans;
	rt += v[x].fi * d, ct += v[x].se * d;
	ra += v[y].fi * d, ca += v[y].se * d;// 更新位置
}

inline void solve() {
	v["U"] = {-1, 0};
	v["D"] = {1, 0};
	v["L"] = {0, -1};
	v["R"] = {0, 1};// 方向数组
	scanf("%lld%lld%lld%lld", &rt, &ct, &ra, &ca);
	scanf("%lld%d%d", &n, &m, &l);
	for (int i = 1; i <= m; i++)
		cin >> s[i] >> a[i];
	for (int i = 1; i <= l; i++)
		cin >> t[i] >> b[i];
	ll d = b[1];// 记录距离当前 j 走完还剩多少步
	for (int i = 1, j = 1; i <= m && j <= l; i++) {
		while (j <= l && a[i] >= d) {// 拆拆拆拆拆
			a[i] -= d;
			move_(d, s[i], t[j]);
			++j, d = b[j];
		}
		if (a[i] < d && a[i]) {// 拆拆拆拆拆
			d -= a[i];
			move_(a[i], s[i], t[j]);
		}
	}
	printf("%lld\n", ans);
}

int main() {// 主函数为本人习惯不喜勿喷 qwq
	int T = 1;
//	scanf("%d", &T);
	while (T--)
		solve();
	return 0;
}
// 时间复杂度为 O(m+l)
```
完结撒花~

---

### 题解 14：题解 AT_abc421_d [ABC421D] RLE Moving

- 作者：JuRuoOIer（UID 476093）
- 发布时间：2025-09-08 16:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bvwkyk3y

# 题解 AT_abc421_d [ABC421D] RLE Moving

[其他题](https://www.luogu.com/article/4kcfxgq3)

从难度评分上已经感受到火药味了。能到水色的 D 题还是少之又少的，即使是“大周”。不过其实说句实话这题真不难，就是……有点麻烦。

首先这题数据范围明示我们按段考虑。从这个思路出发，两人时间相同且方向固定的一段是容易计算的：
- 两人同向：起点相同全程相交，起点不同全程无交。
- 两人不同向：显然走到同一点时路程接起来是直线或者折线，也就是曼哈顿距离，所以我们可以让每人走曼哈顿距离的一半（显然这要求曼哈顿距离是偶数，所以向上还是向下取整随便）然后判断两点是否相等。使用增量数组可以方便地处理这部分。

但实际上两人的每一段是对不起来的，也就是可能是图中这样的：

![](https://cdn.luogu.com.cn/upload/image_hosting/amgha42y.png)

这个时候，我们对于每一个人每一次操作的结束位置都断开一次，也就是变成：

![](https://cdn.luogu.com.cn/upload/image_hosting/m4ocu6tw.png)

看上去操作总次数变多了，但其实显然最多也只会有 $m+k$ 段。然后按照上面的方法处理各段即可得到答案。

**特别注意：对于上述讨论的第二种情况，需要额外判断双方起点是否相同。依照题意，相同显然没有贡献，因为它贡献到上一段了**。这在样例 #4 中有所体现。

小声 BB：怎么代码还厌氧啊/fn

```cpp
cin>>ax>>ay>>bx>>by;
cin>>n>>m>>k;
//top1/2 和 tl1/2 数组存储切分前的操作序列，op1/2 和 l 数组存储切分后的操作序列。
//bps 存所有的断点。上面提到的最后四个数组显然需要开两倍，因为是 m+l 量级的。
//根据作者习惯，代码中 k 对应题目中 l。 
//增量数组 dx 和 dy 的顺序是 UDLR。  
ll tot=0;
for(int i=0;i<m;i++){
	char ch;
	cin>>ch>>tl1[i];
	if(ch=='U')top1[i]=0;
	if(ch=='D')top1[i]=1;
	if(ch=='L')top1[i]=2;
	if(ch=='R')top1[i]=3;
	tot+=tl1[i];
	bps[p++]=tot; 
}
tot=0;
for(int i=0;i<k;i++){
	char ch;
	cin>>ch>>tl2[i];
	if(ch=='U')top2[i]=0;
	if(ch=='D')top2[i]=1;
	if(ch=='L')top2[i]=2;
	if(ch=='R')top2[i]=3;
	tot+=tl2[i];
	bps[p++]=tot; 
}
//切分操作序列阶段 
sort(bps,bps+p);
p=unique(bps,bps+p)-bps;
ll pos=0;tot=0; 
for(int i=0;i<m;i++){
	while(pos<p&&tot+tl1[i]>=bps[pos]){
		ll tmp=bps[pos]-tot;
		tot+=tmp;
		tl1[i]-=tmp;
		op1[pos]=top1[i];
		l[pos]=tmp;
		pos++;
	}
}
pos=0;tot=0; 
for(int i=0;i<k;i++){
	while(pos<p&&tot+tl2[i]>=bps[pos]){
		ll tmp=bps[pos]-tot;
		tot+=tmp;
		tl2[i]-=tmp;
		op2[pos]=top2[i];
		l[pos]=tmp;
		pos++;
	}
}
//计算阶段 
ll ans=0;
for(int i=0;i<p;i++){
	//计算 
	if(op1[i]==op2[i]){
		ans+=l[i]*(ax==bx&&ay==by);
	}
	else{
		ll dis=(abs(ax-bx)+abs(ay-by))/2;
		if((ax!=bx||ay!=by)&&l[i]>=dis){
			ans+=(ax+dx[op1[i]]*dis==bx+dx[op2[i]]*dis&&ay+dy[op1[i]]*dis==by+dy[op2[i]]*dis);
		}
	}
	//移动 ，注意本题是数组坐标系而不是平时用的坐标系 
	ax+=dx[op1[i]]*l[i];
	ay+=dy[op1[i]]*l[i];
	bx+=dx[op2[i]]*l[i];
	by+=dy[op2[i]]*l[i];
}
cout<<ans;
```

---

