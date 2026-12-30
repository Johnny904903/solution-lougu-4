# AT_arc212_a [ARC212A] Four TSP

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 枚举
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc212_a

## 题目描述

有一个包含 $4$ 个顶点（编号为 $1,2,3,4$）的完全图。

现在你需要为每条边分配权值。每条边的权值应为正整数，且六条边的权值之和恰好等于 $K$。
更正式地说，你需要选择正整数 $x_{i,j}\ (1 \leq i < j \leq 4)$，使得 $\sum_{1 \leq i < j \leq 4}x_{i,j} = K$，并将权值 $x_{i,j}$ 分配给连接 $i$ 和 $j$ 的边。

对于加权图 $G$，定义 $f(G)$ 为通过所有顶点的一个环（即经过全部 $4$ 个顶点的一个环，其实是哈密顿环）上边权之和的最小值。请你计算所有可能的 $G$ 的 $f(G)$ 之和，并对 $998244353$ 取模后输出。

什么是完全图？完全图是指每一对不同的点之间都恰好有一条边的图。

## 输入格式

输入为标准输入，格式如下：

> $K$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
7
```

### 样例输出 #1

```text
24
```

### 样例输入 #2

```text
2026
```

### 样例输出 #2

```text
513760748
```

## 提示

### 样例解释 1

所有合法的图是这样的：有一条边权为 $2$，其他五条边权为 $1$。这样的图共有 $6$ 个，每个图的 $f(G) = 4$，所以答案为 $24$。

### 数据范围

- $6 \leq K \leq 5000$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：AT_arc212_a [ARC212A] Four TSP题解

- 作者：zpy12345（UID 920886）
- 发布时间：2026-04-21 16:44
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/elz38g27

~~突然意识到再不写题解估值就要掉没了。~~

依旧安利[博客](https://blog.csdn.net/weixin_46785057/article/details/160376836?sharetype=blogdetail&sharerId=160376836&sharerefer=PC&sharesource=weixin_46785057&spm=1011.2480.3001.8118)。
## 思路
容易发现符合题意的哈密顿环只有以下三种情况。
::::info[防止图片影响观感]
![](https://cdn.luogu.com.cn/upload/image_hosting/1xlovpuw.png)
![](https://cdn.luogu.com.cn/upload/image_hosting/c19fjgyh.png)
![](https://cdn.luogu.com.cn/upload/image_hosting/49pe0mfu.png)
::::
于是我们可以枚举每一条边的值，判断是三种情况中的哪一个，时间复杂度 $O(K^6)$。

这样的复杂度显然无法接受，不过我们发现，边 $\left ( 1,2 \right ) $ 与 $\left ( 3,4 \right ) $ 一定是同时存在于哈密顿环中/都不在哈密顿环中，边 $\left ( 1,4 \right ) $ 与 $\left ( 2,3 \right ) $、边 $\left ( 1,3 \right ) $ 与 $\left ( 2,4 \right ) $ 同理。于是我们可以直接枚举边 $\left ( 1,2 \right ) $ 与 $\left ( 3,4 \right ) $ 的边权和、边 $\left ( 1,4 \right ) $ 与 $\left ( 2,3 \right ) $ 的边权和、边 $\left ( 1,3 \right ) $ 与 $\left ( 2,4 \right ) $ 的边权和，判断是三种情况的哪一种，然后乘上相应分配的方案数即可。时间复杂度 $O(K^2)$（显然只要知道两组边的边权和，第三组边的边权和就可以求出了）。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int mod=998244353;
int k;
int main()
{ 
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>k;
	int ans=0;
	for(int i=2;i<=k;i++)
		for(int j=2;i+j<=k;j++)
		{
			int p=k-i-j;
			if(p<2) continue ;
			int sum1=i+j,sum2=i+p,sum3=j+p;
			ans+=(p-1)*1ll*(j-1)%mod*(i-1)%mod*min(sum1,min(sum2,sum3))%mod;
			ans%=mod;
		}
	cout<<ans;
	return 0;
}
```

---

### 题解 2：题解：AT_arc212_a [ARC212A] Four TSP

- 作者：Sharkat_Star（UID 1508216）
- 发布时间：2026-01-13 11:20
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/h52519mv

## 题意简述
给定一个四个结点分别编号为 $1,2,3,4$ 的完全图。

现在你要给这个图上的 $6$ 条边赋权值，要求：
+ 每条边的权值都是正整数。
+ 所有边权之和等于 $K$。

更正式地，你可以选择正整数 $x_{i,j}$（$1\le i,j\le 4$）为连接结点 $i$ 与结点 $j$ 的边权值，使得 $\sum_{1\le i,j\le 4} x_{i,j}=K$。

对于已经赋完边权的图 $G$，令 $f(G)$ 为图中**穿过全部 $4$ 个顶点**的最小环的边权和。

求所有可能的 $G$ 所对应的 $f(G)$ 之和对 $998244353$ 取模的结果。

:::info[什么是完全图？]
[完全图](https://oi-wiki.org/graph/concept/#%E7%89%B9%E6%AE%8A%E7%9A%84%E5%9B%BE)：若无向简单图 $G$ 满足任意不同两点间均有边，则称 $G$ 为**完全图 (complete graph)**。
:::
## 解题思路
考虑 $G$ 中的最小环有哪些可能。不难发现，只有下面 $3$ 种环的情况存在：

![](https://cdn.luogu.com.cn/upload/image_hosting/y76ojqci.png)  
$\footnotesize{如图中红色部分为存在的最小环}$

既然是最小环，说明未被选中的两条边（上图中黑色部分）恰是边权值**之和**最大的两条边。

我们不妨将（1）中未被选中的两条边权值之和设为 $A$，将（2）中未被选中的两条边权值之和设为 $B$，将（3）中未被选中的两条边权值之和设为 $C$，可以发现，一张图正好能被 $A,B,C$ 分成 $3$ 个部分，所以 $A+B+C=K$。

那么，只要知道 $A,B,C$ 的值，我们就可以算出 $f(G)$。

所以我们枚举 $A$ 和 $B$，然后算出 $C=K-A-B$，就可以得到此时的 $f(G)=K-\max(A,B,C)$。

那么这样的图有几个呢？

设 $A=x+y$（即两条边的边权分别为 $x,y$），那么，因为 $x,y\ge 1$，所以 $x$ 可以取 $1\sim A-1$，共有 $A-1$ 个取值。对于每一个 $x$，$y$ 有固定的相应取值。所以一共有 $A-1$ 种情况可以凑出 $A$。

同理，有 $B-1$ 种情况可以凑出 $B$，$C-1$ 种情况可以凑出 $C$，那么这个图就一共有 $(A-1)(B-1)(C-1)$ 种情况。

所以令答案为 $ans$，则：
$$ans=(\sum^{K-4}_{A=2} \sum^{K-A-2}_{B=2} K-\max(A,B,C))\bmod 998244353$$

时间复杂度 $O(K^2)$，毫无压力.

代码很好写，建议大家自己实现。
## AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
long long const mod=998244353;
long long ans=0;
int K;
inline long long read(){
	char ch=getchar();
	long long res=0;
	int f=1;
	while(!isdigit(ch)){
		if(ch=='-'){
			f=-1;
		}
		ch=getchar();
	}
	while(isdigit(ch)){
		res=(res<<1)+(res<<3)+(ch^48);
		ch=getchar();
	}
	return res*f;
}
inline void print(long long x){
	if(x<0){
		putchar('-');
		x=-x;
	}
	if(x>9){
		print(x/10);
	}
	putchar((x%10)^48);
}
inline void solve(){
	for(int i=2;i<=K-4;++i){
		for(int j=2;j+i<=K-2;++j){
			int k=K-i-j;
			ans=(ans+((i-1)%mod*(j-1)%mod*(k-1)%mod)%mod*(K-max(i,max(j,k)))%mod)%mod;
		}
	}
}
int main(){
	K=read();
	solve();
	print(ans);
	return 0;
}
/*
 ____   _                     _
|  __| | |                   | |  __           _    __/\__
| |__  | |___   _____   ___  | | / /  _____   | |   \    /
|__  | |  _  | |  _  | |  _| | |/ /  |  _  | |   |  /____\
 __| | | | | | | |_| | | |   | |\ \  | |_| |  | |
|____| |_| |_| |___|_| |_|   |_| \_\ |___|_|  |_|           */

```

---

### 题解 3：AT_arc212_a [ARC212A] Four TSP Solution(附带启发式)

- 作者：hard_shuati（UID 1045401）
- 发布时间：2026-04-24 16:13
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3ln1z4xp

[启发式版本](https://www.luogu.com.cn/article/yzv1ynqu)

依旧 ARC T1 放水。

明显可以走“先暴力，然后优化”的路线。

注意到顶点数为 $4$ 这个性质，尝试推理所有的哈密尔顿回路的可能经过边情况。

设图上四个点从左上开始依次为 $A,B,C,D$。

则很明显，只有 $3$ 种从 $A$ 出发的不同哈密尔顿回路：

1. $A \to B \to D \to C \to A$
1. $A \to B \to C \to D \to A$
1. $A \to C \to B \to D \to A$

注意到可以合并对边 $AB,CD$ 的枚举，对边 $AC,BD$ 的枚举，对边 $AD,BC$ 的枚举，将它们合并为 $3$ 组（因为同一组中的两条边在任意哈密尔顿回路中一定要么都经过要么都不经过）。

因此，其实只需要枚举前 $2$ 组边权值和 $v_1$、$v_2$，第 $3$ 组边权值和 $v_3$ 即可确定。计算答案时要乘上 $(v_1-1)(v_2-1)(v_3-1)$（这相当于拆这些组为两条单边）。

注意取 $\max$，以及判重。

时间复杂度 $\Theta(n^2)$。

:::info[参考代码]

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long li;
const int moi=998244353;
int h(int x, int y) {
	return (x%moi+y%moi)%moi;
}
int g(int x, int y) {
	return ((x%moi-y%moi)%moi+moi)%moi;
}
int f(int x, int y) {
	return (((1ll*x)%moi)*(y%moi))%moi;
}
int ans;
int main() {
    int n;
    cin >> n;
    int lm=n/3;
    for(int k1=2; k1<=lm; k1++) {
        int ly=((n-k1)>>1);
        for(int k2=k1; k2<=ly; k2++) {
            int ci=1;
            int cnt=0;
            if(k1^k2) cnt++;
            if(k1^(n-k1-k2)) cnt++;
            if((n-k1-k2)^k2) cnt++;
            if(cnt>2) ci=6;
            else if(cnt) ci=3;
            ans=h(ans, f(f(f(k1-1, k2-1), f(n-k1-k2-1, ci)), k1+k2));
        }
    }
    cout << ans;
    return 0;
}
//咕咕咕！
```

:::

:::info[以此祭我的这篇题解]


专栏文章审核结果
2026-04-28 07:00
很遗憾，您的《题解：AT_arc212_a [ARC212A] Four TSP》不符合推荐标准。原因是：同一个数学公式应写在一个 LaTeX 环境内，不应分开写，例如 $a + b = c$ 不应写为 $a$ + $b$ = $c$ 或 $a$ $+$ $b$ $=$ $c$。。

专栏文章审核结果
2026-04-25 10:20
很遗憾，您的《题解：AT_arc212_a [ARC212A] Four TSP》不符合推荐标准。原因是：滥用折叠框。

专栏文章审核结果
2026-04-24 20:25
很遗憾，您的《题解：AT_arc212_a [ARC212A] Four TSP》不符合推荐标准。原因是：则上请不要在数学公式中加中文，变量条件请定义英文变量、逻辑条件请使用集合符号。。｜审核管理员：happy_zero，对审核结果有疑问请私信交流。

:::

---

### 题解 4：题解：AT_arc212_a [ARC212A] Four TSP

- 作者：zhujiahao114514（UID 945493）
- 发布时间：2026-04-23 16:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pyqlpppm

## 题意

给一个一共有四个点的完全图加边权，边权和为给定的 $k$，要求在一种合法的分配边权情况下，从这个图中找到哈密顿环并求出所有哈密顿环的边权和的最小值。

## 思路

拥有惊人注意力的我们，可以惊奇的发现，所有的哈密顿环只有以下三种情况。

![](https://cdn.luogu.com.cn/upload/image_hosting/xhvlxkk7.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/wntqutoo.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/4ytno1nk.png)

所以我们就有了暴力的思路，我们可以枚举每一条边的权值，同时计算这三种情况的值，就可以求出答案了。时间复杂度 $O(k^{6})$。

实际上暴力是可以优化的，因为我们只需要枚举前五条边的权值，最后一条边的权值就可以求出来了。时间复杂度 $O(k^{5})$。

正解的话，我们可以发现，每两条对边和两条对角线都是同时出现的，意思就是比如说有 $(1,2)$ 这一条边，那么一定就有 $(3,4)$ 这一条边。所以我们可以枚举每一组对边和对角线的权值和，并进行计算。

我们枚举出来了一个数 $x$，那么我们来计算一下它能产生的贡献。因为 $x$ 是两条边的和且两条边的边权都是正整数，所以他的贡献就是 $x-1$。

根据上面优化暴力的手法，我们可以将时间复杂度优化至 $O(k^{2})$，完全可以通过此题。

## code

```
#include<bits/stdc++.h>
using namespace std;
const int mod=998244353;
int n;
int main()
{
	cin>>n;
	int ans=0;
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=n;j++)
		{
			int k=n-i-j;
			if(k<1) break;
			ans=(ans+1ll*(i-1)*(j-1)%mod*(k-1)%mod*min(i+j,min(i+k,j+k))%mod)%mod;
		}
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 5：题解：AT_arc212_a [ARC212A] Four TSP

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-01-13 21:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/v7ud6wjl

其实将题意转化一下就很好做了。

设前三个点构成的三元环的边权分别为 $a,b,c$，第四个点加入的三条边的边权分别为 $d,e,f$，则图中的一个环显然是删除 $(a,d),(b,e),(c,f)$ 中的任意一组边得到的，那么我们要最小化环的边权和，就相当于求：
$$
\sum_{a+b+c+d+e+f=K}K-\max(a+d,b+e,c+f)
$$

直接枚举 $a+d$ 和 $b+e$ 就能知道 $c+f$，方案数就相当于是形如求有多少个 $(x,y)$ 满足 $x+y=n$，方案数显然是 $n-1$。

时间复杂度 $O(K^2)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned ll
const int N=5005;
const ll mod=998244353;
int n;
ll ans;
int main(){
	scanf("%d",&n);
	for(int i=2;i<=n;++i)
		for(int j=2;i+j<n;++j){
			int k=n-i-j;
			if(k<2)continue;
			(ans+=1LL*(i-1)*(j-1)%mod*(k-1)%mod*(n-max({i,j,k})))%=mod;
		}
	printf("%lld",ans);
	return 0;
}

```

::::

---

### 题解 6：题解：AT_arc212_a [ARC212A] Four TSP

- 作者：Frostveil（UID 1420917）
- 发布时间：2026-01-13 15:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0il3445u

其实还是比较好想的。

对于这个图，想要构成一个环，有且仅有这三种情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/123eph5t.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

## 暴力
枚举前五条边的大小，最后一条边可以算出来。时间复杂度： $O(n^5)$ 。

## 优化
我们发现一个结论：如果选的四条边构成了环，那么某一条已选择的边所对应的对边也一定被选择！

所以我们只需要枚举两组对边，然后计算即可。对于每组对边，枚举两边的和 $sum$ ，则在一组对边中，有 $sum-1$ 种分配情况。那么时间复杂度就成了 $O(n^2)$ 。

注意每条边分配的大小必须 $≥1$ 。

## code
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353;
int n,ans;
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=2;i+4<=n;i++){
		for(int j=2;i+j+2<=n;j++){
			int k=n-i-j;
			ans=(ans+(i-1)*(j-1)*(k-1)%mod*min({i+j,i+k,j+k}))%mod;
		} 
	}
	cout<<ans;
}
```

---

### 题解 7：题解：AT_arc212_a [ARC212A] Four TSP

- 作者：Risen_Wind（UID 427045）
- 发布时间：2026-01-13 10:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1rymwqh8

水题（~~我不会告诉你我写了一个半小时的代码~~）。

首先我们很容易发现两个显而易见的结论：

1. 要走一圈回到起点的路径方案数就三种：

![](https://cdn.luogu.com.cn/upload/image_hosting/jtf18tki.png)

2. 两条横着或竖着或斜着的边要么都走，要么都不走。

所以我们首先让着六条边每边的边权都为 $1$（因为边权不能为 $0$），然后把剩下的和进行分配。

根据第二条结论，我们可以选择枚举横着的边的边权和、竖着的边的边权和、斜着的边的边权和。这样时间复杂度是 $O(k^3)$。

但是我们很容易想到：如果确定了横着的和竖着的边的边权和，那么斜着的边的边权和就能确定了，所以我们直接删去一层循环，时间复杂度 $O(k^2)$，可过。

现在我们假设横着的边的边权和为 $i$，竖着的边的边权和为 $j$，斜着的边的边权和为 $l=k-i-j$，那么我们可以得到最小的路径长度是 $\min\{i+j+4,i+l+4,j+l+4\}$。因为横着的边边权和为 $i$，一共有两条边，所以就相当于要把 $i$ 拆成两个数字的和的形式，求这个拆分的方案数。因为一个数确定了另一个数也肯定跟着确定了，所以我们只需要看一个数能够选多少种情况。显然，在 $[0,i]$ 这个范围内有 $i+1$ 种选择的方案。

对于竖着的、斜着的边我们同样如此。最终可以得到：路径和为 $\min\{i+j+4,i+l+4,j+l+4\}$ 的图的方案数为 $(i+1)\cdot(j+1)\cdot(l+1)$，所以对答案的贡献就是 $\min\{i+j+4,i+l+4,j+l+4\}\cdot(i+1)\cdot(j+1)\cdot(l+1)$。然后把它们累加起来就行了。

整理一下：其实我们要求的答案就是下面这个式子。

$$\sum_{i=0}^{k-6}\sum_{j=0}^{k-i-6}\min\{i+j+4,i+(k-i-j)+4,j+(k-i-j)+4\}\cdot(i+1)\cdot(j+1)\cdot(k-i-j+1)$$

核心代码：

```cpp
k-=6;
int ans=0;
for(int i=0;i<=k;i++)
{
  for(int j=0;j+i<=k;j++)
  {
    int z=k-i-j;
    ans=(ans+min({i+j+4,i+z+4,j+z+4})*(i+1)%mod*(j+1)%mod*(z+1)%mod)%mod;
  }
}
```

---

### 题解 8：题解：AT_arc212_a [ARC212A] Four TSP

- 作者：__biu_biu_biu__（UID 1238483）
- 发布时间：2026-04-27 22:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2fvg1xie

很简单的小清新数学题。

我们发现从原图中找 $4$ 条边出来要构成环，只有 $3$ 中情况，分别是：

![](https://cdn.luogu.com.cn/upload/image_hosting/xhvlxkk7.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/wntqutoo.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/4ytno1nk.png)

我们很容易发现性质：$(1,2)$ 和 $(3,4)$ 一定成对出现，$(1,3)$ 和 $(2,4)$ 一定成对出现，$(1,4)$ 和 $(2,3)$ 一定成对出现。

证明很简单，假设你选了边 $(x,y)$，则剩下两个点一定需要一条直接相连的边 $(z,w)$ 去链接。

我们将两条边 $(x,y)$ 与 $(z,w)$ 捆绑起来变成一个权值，相当于从 $3$ 个数中选 $2$ 个让权值和最小。此时我们的题意就变成了：求 $\sum\limits_{A+B+C=k} k-\max(A,B,C)$。

可以枚举 $A$ 和 $B$，时间复杂度 $O(k^2)$，注意最后一步需要乘上 $(A-1)(B-1)(C-1)$，因为满足 $x+y=A,x>0,y>0$ 的对一共有 $A-1$ 个，其余同理，[代码]()。

---

### 题解 9：题解：AT_arc212_a [ARC212A] Four TSP

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-01-14 12:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3cn1i6xf

# ARC212A
## 题意
有一个四阶完全图，现在给每个边赋 $1\sim K$ 的权值，且六条边的权值之和恰好为 $K$，求所有赋值方案的最小四元环之和，$6\le K\le 5000$。

## 做法
首先，最小值很烦，所以考虑用容斥处理：令 $g(x)$ 表示最小四元环大于等于 $x$ 的方案数，则答案显然就是 $\sum_{i=1}^n g(x)$。

接下来考虑如何求 $g(x)$。注意到考虑四元环的权值和太复杂了，可以反过来考虑没选的两条边，使其权值和小于等于 $K-x$。

![](https://cdn.luogu.com.cn/upload/image_hosting/yndh5t2l.png)

按上图给所有边标号，可知三种四元环分别不选 $1$ 号和 $6$ 号、$2$ 号和 $5$ 号、$3$ 号和 $4$ 号边。因此将每组边视为一个整体，$g(x)$ 转化为三个 $[2,K]$ 之间的数，和为 $K$，求所有方案三个数减 $1$ 的乘积之和。

这是个背包问题，设 $f_{i,j}$ 表示考虑前 $i$ 个数，和为 $j$ 的方案数。

则有如下状态转移方程：
$$f_{i,j}=\sum_{k=2}^{x}(k-1)f_{i-1,j-k}$$

直接做是 $O(K^2)$ 的，过不了，可用前缀和优化变成 $O(K)$。

总复杂度 $O(K^2)$。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=5005,mod=998244353;
int n,f[5][N],s[5][N],t[5][N],r;
inline void initst(int x){
	for(int i=1;i<=n+1;i++)s[x][i]=s[x][i-1]+f[x][i]; // f 的前缀和（为了方便把下标全部向右移动了一位）
	for(int i=1;i<=n+1;i++)(t[x][i]=t[x][i-1]+f[x][i]*(n-i+2)%mod)%=mod; // f*(n-i+1) 的前缀和
}
inline void solve(int x){
	for(int i=1;i<=n+1;i++)f[0][i]=0;
	f[0][1]=1;
	for(int i=1;i<=3;i++){
		initst(i-1);
		for(int j=3;j<=n+1;j++){
			f[i][j]=((t[i-1][j-2]+mod-t[i-1][max(j-x-1,0ll)])%mod+mod-(s[i-1][j-2]+mod-s[i-1][max(j-x-1,0ll)])*(n-j+3)%mod)%mod; // 前缀和优化 DP
		}
	}
	(r+=f[3][n+1])%=mod; // 答案：f[3][n]
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n-1;i++)solve(i);
	cout<<r;
	return 0;
}
```
:::

---

### 题解 10：A

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2026-01-12 21:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3inkpyb9

这个环等价于图去掉不共点的两条边。

考虑把图按照，$1→2,3→4$，$1→3,2→4$，$1→4,2→3$ 分成三组。任选两组和最小，也就是扔掉最大的。

考虑枚举最大和次大的组的和，时间复杂度 $O(k^2)$。

ps：容易想到平方差或组合意义拆式子做到 $O(k)$，但分讨很史，不管了。

---

### 题解 11：AT_arc212_a [ARC212A] Four TSP

- 作者：_Arlecchino__（UID 1228834）
- 发布时间：2026-01-12 10:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2it47sft

## AT\_arc212\_a \[ARC212A] Four TSP

### 题意：

有一个由 4 个节点构成的完全图。

给定 $k$ 表示该图中所有边的权值和。

求出所有可能图中，经过四个节点的最小环的边权总和。

### 思路：

题目要求的是经过**四个节点**的最小环边权和，可以发现只有三种情况能经过四个节点：

![](https://cdn.luogu.com.cn/upload/image_hosting/15a2y9kl.png)

于是就有一种很直接的做法：

分别枚举左右对边之和 $i$、上下对边之和 $j$，用 $k$ 减去这两种得到中间斜线之和 $l$。

然后得到三种情况的最小值 $mn$。

不难发现，若一组边的和为 $x$，则这组边有 $(x-1)$ 种组合情况。

所以，若 $mn = (i + j)$，每个 $mn$ 对答案的贡献就是 $(i - 1) \times (j - 1) \times (l - 1) \times mn$。

到这里就做完了，代码很好实现，注意取模。

### 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353; 
int k,ans;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>k;
	for(int i=1;i<=k-4;i++){
			for(int l=1;l<=k-i-2;l++){
						int p=k-i-l;
						int mn=min({i+l,i+p,l+p});
						if(i+l==mn){
							ans+=(i-1)*(l-1)%mod*(p-1)%mod*mn%mod;
						}else if(i+p==mn){
							ans+=(i-1)*(l-1)%mod*(p-1)%mod*mn%mod;
						}else{
							ans+=(i-1)*(l-1)%mod*(p-1)%mod*mn%mod;
						}
						ans%=mod;
			}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 12：题解：AT_arc212_a [ARC212A] Four TSP

- 作者：fan_xiaoyi（UID 1495223）
- 发布时间：2026-01-13 10:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7gurqkvv

# AT_arc212_a [ARC212A] Four TSP
## 思路
考虑如何构造出一个经过 $4$ 个点的环。  
定义不存在任何端点为同一个点的两条边是一组对边。  
画图后，我们发现，只有任意两组对边才可以组成一个符合题目要求的环。  
考虑枚举这三组对边分别的长度和。  
发现第三组对边的长度和可以由前两组求得，并且必定存在合法的六条边的长度分配。  
则枚举两组对边长度和 $a,b$，第三组对边长度和为 $c$。  
而具体到每一条边时，已知和为 $p$，则长度分配方法有 $p-1$ 种。  
最后将题目转化为这个式子（设 $c=k-a-b$）：  
$$\sum_{a=1}^{k-2}\sum_{b=1}^{k-1-a}(k-\max(a,b,c))\times(a-1)\times(b-1)\times(c-1)$$    
直接按照这个式子实现即可。  
要注意 $a,b,c$ 都是正整数，注意判边界条件。  
## 代码
```cpp
#include<bits/stdc++.h>
#define fir first
#define sec second 
#define int long long
#define pii pair<int,int>
#define fep(i,s,e) for(int i=s;i<e;i++)
#define pef(i,s,e) for(int i=s;i>e;i--)
#define rep(i,s,e) for(int i=s;i<=e;i++)
#define per(i,s,e) for(int i=s;i>=e;i--)
namespace FastIO{
	template<typename T>inline void read(T &x){
		x=0;int f=1;char c=getchar();
		for(;!isdigit(c);c=getchar())if(c=='-')f=-1;
		for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);x*=f;
	}
	template<typename T,typename...Args>
    inline void read(T &x,Args&...args){
        read(x);
        read(args...);
    }
	template<typename T>void print(T x){
		if(x<0)x=-x,putchar('-');
		if(x>9)print(x/10);
		putchar((x%10)^48);
	}
}
using namespace std;
using namespace FastIO;
const int mod=998244353;
int k,ans;
signed main(){
	read(k);
	rep(a,1,k-2){
		rep(b,1,k-1-a){
			int c=k-a-b;
			int val=(a+b+c)-max({a,b,c});
			ans+=val*(a-1)%mod*(b-1)%mod*(c-1)%mod;
			ans%=mod;
		}
	}
	print(ans);
}
```

---

### 题解 13：Four TSP

- 作者：Antimony_（UID 1098931）
- 发布时间：2026-01-12 10:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9m35nn8h

省流：Ad-Hoc。

### Statement
有一个包含四个顶点的完全图。现在你需要为六条边中的每一条分配权重。每个权重应为正整数，并且六个权重之和必须恰好为 $K$。

更正式的，你选择正整数 $x_{i,j}(1 \le i < j \le 4)$，使得 
$$\sum_{1 \le i < j \le 4}x_{i,j}=K$$

并将权重 $x_{i,j}$ 分配给连接顶点 $i$ 和 $j$ 的边。

对于这个带权图 $G$，令 $f(G)$ 为经过所有顶点的圈中边权重之和的最小值。求所有可能的 $f(G)$ 之和，并对 $998244353$ 取模。

### Solution
一共有 3 种可能的匹配：
- 边 $(1,2)$ 和 $(3,4)$
- 边 $(1,3)$ 和 $(2,4)$
- 边 $(1,4)$ 和 $(2,3)$

设三个匹配的权重分别是 $i,j,k$，满足 $i,j,k \ge 2$ 并且 $i+j+k=K$。

我们得到了确定的 $i,j,k$，那么每种边权分配能得到这三个匹配权重 $=(i-1) \times (j-1) \times (k-1)$，$f(G)=K- \max(i,j,k)$。

总结：枚举三个匹配的权重，计算对应的最短圈长度 $\times$ 分配方案数，全部加起来就是答案。

### Code
```cpp
#include<bits/stdc++.h>
#define int long long
namespace FastIO{
    template<typename T>inline void read(T &x){
        x=0;int f=1;char c=getchar();
        for(;!isdigit(c);c=getchar())if(c=='-')f=-1;
        for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);x*=f;
    }
    template<typename T,typename...Args>
    inline void read(T &x,Args&...args){
        read(x);
        read(args...);
    }
    template<typename T>void print(T x){
        if(x<0)x=-x,putchar('-');
        if(x>9)print(x/10);
        putchar(x%10^48);
    }
}
using namespace FastIO;
using namespace std;
const int mod=998244353;
int n,ans;
signed main(){
	read(n);
	for(int i=1;i<=n-2;i++){
		for(int j=1;j<=n-i-1;j++){
			int k=n-i-j;
			int val=(i+j+k)-max({i,j,k});
			ans=(ans+val*(i-1)%mod*(j-1)%mod*(k-1)%mod)%mod;
		}
	}
	print(ans);
}
```

---

### 题解 14：题解：AT_arc212_a [ARC212A] Four TSP

- 作者：CrystalCore（UID 1332423）
- 发布时间：2026-01-13 09:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x4zimbni

~~T1 写完直接开始写题解了喵，反正是 Unrated 喵~~

# 题目描述

有一个 $4$ 个顶点的完全图，需要为 $6$ 条边分配正整数权值，使得所有权值之和恰好等于 $k$。

然后，对于每个可能的带权图 $G$，定义 $f(G)$ 为经过**所有**顶点的环中边权值之和的最小值。

计算所有可能的 $G$ 中 $f(G)$ 的总和，对 $998244353$ 取模。

# 解题思路

随便画个草图就可以轻易地发现，在 $4$ 个顶点的完全图中，经过所有顶点的环只有 3 种本质不同的结构：

- 类型 1：1 -> 2 -> 3 -> 4 -> 1
- 类型 2：1 -> 2 -> 4 -> 3 -> 1
- 类型 3：1 -> 3 -> 2 -> 4 -> 1

那我们设 $6$ 条边的权值分别为 $a,b,c,d,e,f$，对应关系如下：

- $a = x_{1,2}$, $b = x_{2,3}$, $c = x_{3,4}$
- $d = x_{4,1}$, $e = x_{1,3}$, $f = x_{2,4}$

那么代换进去，三种环的权值和为：

- $S_A = a + b + c + d$
- $S_B = a + f + c + e$
- $S_C = e + b + f + d$

也就是 $f(G) = \min (S_A, S_B, S_C)$。

由于所有权值都是正整数并且和为 $k$，我们设 $n = k - 6$，则 $a,b,c,d,e,f$ 可以表示为 $a=1+A$, $b=1+B$, …, $f=1+F$，其中 $A,B,C,D,E,F \ge 0$ 且 $A+B+C+D+E+F = n$。

那么最终目标就是计算：

$$
\text{ans} = \sum_{A+B+C+D+E+F = n} \min (S_A, S_B, S_C)
$$

（以下将 $\sum_{A+B+C+D+E+F = n}$ 简写为 $\sum$，不然太长了喵）

其中 $S_A = 4 + (A+B+C+D)$，$S_B = 4 + (A+F+C+E)$，$S_C = 4 + (E+B+F+D)$。

然后我们想到了容斥原理来求：

$$
\sum \min (S_A, S_B, S_C)
$$

那么：

$$
\begin{aligned}
\sum \min (S_A, S_B, S_C) &= \sum S_A + \sum S_B + \sum S_C \\
&- \sum \max (S_A, S_B) - \sum \max (S_A, S_C) - \sum \max (S_B, S_C) \\
&+ \sum \max (S_A, S_B, S_C)
\end{aligned}
$$

由于对称性：

$$
\sum S_A = \sum S_B = \sum S_C
$$

$$
\sum \max (S_A, S_B) = \sum \max (S_A, S_C) = \sum \max (S_B, S_C)
$$

因此：

$$
\text{ans} = 3 \times \sum S_A - 3 \times \sum \max (S_A, S_B) + \sum \max (S_A, S_B, S_C)
$$

最终答案就是：

$$
\text{ans} = (n+4) \times C_{\text{tot}} - 3a + 3b - c
$$

~~好多公式啊喵，打起来很费劲的喵~~

# Code

**为你献上！**

```cpp
#include <bits/stdc++.h>
#define ll long long
#define str string
#define db double

// 非常强悍的快读，没有之一
static char buf[1 << 20], *p(0), *top(0);
#define getchar() (p == top && (top = (p = buf) + fread(buf, 1, sizeof buf, stdin)), *p++)

namespace FastIO {
template <typename T>
inline void read(T& x) {
	x = 0;
	ll f = 1;
	char c = getchar();
	while (c < '0' || c > '9') {
		if (c == '-')
			f = -1;
		c = getchar();
	}
	while (c >= '0' && c <= '9') {
		x = (x << 1) + (x << 3) + (c ^ 48);
		c = getchar();
	}
	x *= f;
}
template <typename T, typename... Args>
inline void read(T& x, Args&... args) {
	read(x);
	read(args...);
}
template <typename T>
inline void write(T x) {
	if (x < 0)
		x = -x, putchar('-');
	if (x > 9)
		write(x / 10);
	putchar(x % 10 + 48);
}
} // namespace FastIO

using namespace FastIO;
using namespace std;

constexpr ll MAXN = 5010, mod = 998244353;
ll k, n, fct[MAXN], ict[MAXN];

// 快速幂
inline ll fast_pow(ll a, ll b) {
	ll ret = 1;
	while (b) {
		if (b & 1)
			(ret *= a) %= mod;
		(a *= a) %= mod, b >>= 1;
	}
	return ret;
}

// 初始化阶乘和逆元
inline void init(ll n) {
	fct[0] = 1;
	for (ll i = 1; i <= n; ++i)
		fct[i] = fct[i - 1] * i % mod;
	ict[n] = fast_pow(fct[n], mod - 2);
	for (ll i = n - 1; i >= 0; i--)
		ict[i] = ict[i + 1] * (i + 1) % mod;
}

// 组合数 C(n, k) mod mod
inline ll C(ll n, ll k) {
	if (k < 0 || k > n)
		return 0;
	return fct[n] * ict[k] % mod * ict[n - k] % mod;
}

int main() {
	read(k);
	n = k - 6;  // 转化为非负整数变量
	init(n + 10);  // 预处理阶乘和逆元

	// 方程 A + B + C + D + E + F = n 的非负整数解个数
	ll C_tot = C(n + 5, 5);

	// sum S_A
	ll a = 0;
	for (ll i = 1; i <= n; ++i) {
		// 当 A + B + C + D = i 时，E + F = n - i 的解数
		ll cmb = C(n - i + 3, 3);
		ll trm = cmb * i % mod * (i + 1) % mod;  // i 对应权值与贡献
		(a += trm) %= mod;
	}

	// sum max(S_A, S_B) 和 sum max(S_A, S_B, S_C)
	ll b = 0, c = 0;
	for (ll i = 0; i <= n; ++i)  // i = A + B + C + D
		for (ll j = 0; j <= n - i; ++j) {  // j = A + F + C + E
			// factor 等于 (A + B + C + D) = i 且 (A + F + C + E) = j 成立时解的数量
			ll factor = (i + 1LL) * (j + 1) % mod * (n - i - j + 1) % mod;

			// max(S_A, S_B)
			ll cnt_b = ((n > max(i + j, n - j)) ? (n - max(i + j, n - j)) : 0);
			(b += factor * cnt_b) %= mod;

			// max(S_A, S_B, S_C)
			ll cnt_c = ((n > max({i + j, n - j, n - i})) ? (n - max({i + j, n - j, n - i})) : 0);
			(c += factor * cnt_c) %= mod;
		}

	// 最终答案
	ll ans = ((n + 4) * C_tot % mod - 3 * a % mod + 3 * b % mod - c % mod) % mod;
	(ans += mod) %= mod;  // 确保结果非负

	write(ans), putchar('\n');
	return 0;
}
```

点个[关注](https://www.luogu.com.cn/user/1332423)吧喵\~

---

### 题解 15：AT_arc212_a

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-01-12 11:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tyargfrc

尝试用新方法写题解的第一篇。建议读者在确保已经知道前文中的结论后再阅读后面的。
## 做法

:::::info[怎么样是最小环]
::::error[错误思考]
比较容易想偏为：最小的四条边就是最小环。显然是错误的，因为这样就连连通都无法保证。
::::
::::success[正确结论]
一个节点数为 $6$ 的完全图。将其分成三个部分。中间交叉的两个边为一部分，周围四条边互为对边的为一部分。

如图。

![](https://cdn.luogu.com.cn/upload/image_hosting/bwdsim6c.png)

**而一个经过所有点的环，它一定是这三部分中任选两个部分组成的**。那么最小环就是之中较小的两个。
::::
:::::

::::info[怎么计数【我爱数数】]
枚举这三个部分的两边之和。然后对于当前每个部分的边权和分别为 $a,b,c$。而每组加入之和为 $x$，那么一共就有 $x-1$ 中组内分配方式。
那么当前情况的方案数就是。 
$$(a-1)(b-1)(c-1)$$
贡献就是。
$$(K-\max\{a,b,c\})\times(a-1)(b-1)(c-1)$$
::::

::::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
int W,ans=0; 
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>W;
	for(int x=2;x<=(W-4);x++)
	{
		for(int y=2;y+x<=W-2;y++)
		{
			int z=W-x-y;
			int sum=W-max({x,y,z});
//			cout<<x<<" "<<y<<" "<<z<<" "<<sum<<"\n"; 
			int cnt=sum*(((x-1)*(y-1)*(z-1))%mod)%mod;
			ans=(ans+cnt)%mod;
		}
	}
	cout<<ans;
	return 0;
}
```
::::

---

