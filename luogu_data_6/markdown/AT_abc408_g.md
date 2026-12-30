# AT_abc408_g [ABC408G] A/B < p/q < C/D

- 难度：省选/NOI−（difficulty=6）
- 标签：类欧几里得算法, Stern-Brocot 树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc408_g

## 题目描述

给你四个正整数 $A,B,C,D$，满足 $\displaystyle \frac{A}{B}<\displaystyle \frac{C}{D}$。请求出最小的正整数 $q$，满足存在一个正整数 $p$ 使得 $\displaystyle \frac{A}{B}<\displaystyle \frac{p}{q}<\displaystyle \frac{C}{D}$。

可以证明这样的 $q$ 存在。多组数据。

## 输入格式

多组数据。第一行一个整数 $T(1\le T\le 2\times 10^5)$ 表示数据组数。

对于每组数据，输入一行四个正整数 $A,B,C,D(1\le A,B,C,D\le 10^{18})$。

## 输出格式

对于每组数据，输出一行一个整数表示答案。

## 样例

### 样例输入 #1

```text
5
3 2 2 1
5 2 8 3
1 2 2 1
60 191 11 35
40 191 71 226
```

### 样例输出 #1

```text
3
5
1
226
4
```

## 提示

**样例解释**

对于第一组数据，令 $p=5,q=3$，有 $\displaystyle \frac{3}{2}<\displaystyle \frac{5}{3}<\displaystyle \frac{2}{1}$，所以 $q=3$ 是可行的。

可以证明 $q$ 没有更小的正整数解，故答案为 $3$。

By @[chenxi2009](/user/1020063)

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：ABC408G sol: stern-brocot

- 作者：arrow_king（UID 536743）
- 发布时间：2025-06-03 15:49
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/7nfgwxco

分数比大小题怎么能没有 Stern-Brocot 树的题解呢？

Stern-Brocot 树是一个维护所有最简分数的优雅结构。

假设我们有一个序列，初始含有两个分数 $\dfrac01$ 和 $\dfrac10$。（这里 $\dfrac10$ 严格来说不能看做分数，这里认为是 $+\infty$ 的表示。）

每一轮迭代，我们取序列中所有相邻的分数 $\dfrac ab$ 和 $\dfrac cd$，将一个新的分数 $\dfrac{a+c}{b+d}$ 插入到其中。

比如，第二轮迭代后序列如下：
$$
\dfrac01,\dfrac12,\dfrac11,\dfrac21,\dfrac10
$$
如果把插入新分数看做一个二叉树的结构，就可以抽象出 Stern-Brocot 树的结构：（图来自 oi-wiki）

![stern-brocot](https://oi-wiki.org/math/number-theory/images/stern-brocot-tree.svg)

这棵树有以下性质：（证明见 [oi-wiki](https://oi-wiki.org/math/number-theory/stern-brocot/)）

1. 每次迭代后的分数序列都是单调递增的。
2. 所有分数都是最简分数。
3. 包含所有的正分数。

因为 Stern-Brocot 树是二叉搜索树，因此我们显然可以在上面进行二分搜索来查找到目标分数。由于向左走分数一定减小，向右走分数一定增大，因此我们只需要维护当前访问的区间是 $\left(\dfrac ab,\dfrac cd\right)$，比较 $\dfrac{a+c}{b+d}$ 与目标分数的大小关系即可。

查找 $\dfrac pq$ 时这样朴素的搜索复杂度为 $O(p+q)$，无法接受。考虑到复杂度高的原因是在当前区间的界与目标分数较近时收敛缓慢，会重复向左/右跳很多次。考虑 $O(1)$ 求出向一个方向跳的次数。驾驶向左跳 $t$ 次，当前分数变为 $\dfrac{a+tc}{b+td}$。解方程 $\dfrac{a+tc}{b+td}<\dfrac pq$ 即可。向右跳同理。

考虑到一次换方向会使得分子分母各至少乘 $2$，因此这样跳的复杂度是 $O(\log(p+q))$。

回到这个题，要求找到 $\dfrac ab<\dfrac pq<\dfrac cd$，我们只需要在 $\dfrac pq>\dfrac ab$ 的条件下满足 $\dfrac pq<\dfrac cd$ 即可，因为分母按照深度递增，我们只需要保证 $\dfrac pq$ 是满足条件的情况下最靠边的一个（也就是同向跳跃最少的一个）即可。

单次查询的复杂度是 $O(\log a+\log b+\log c+\log d)$，可以通过。

因为值域有点大，要写 `__int128` 才能通过。

```cpp
pll ans;
i128 A,B,C,D;
il bool Less(i128 a,i128 b,i128 c,i128 d) {return a*d<b*c;}
il void solve(i128 a,i128 b,i128 c,i128 d) {
	i128 n=a+c,m=b+d;
	if(Less(A,B,n,m)&&Less(n,m,C,D)) return ans=mkp(n,m),void();
	if(!Less(A,B,n,m)) {
		i128 t=(m*A-n*B)/(c*B-d*A);
		solve(n+t*c,m+t*d,c,d);
	}
	else {
		i128 t=(m*C-n*D)/(a*D-b*C);
		solve(a,b,n+t*a,m+t*b);
	}
}
```

---

### 题解 2：题解：AT_abc408_g [ABC408G] A/B < p/q < C/D

- 作者：Crazyouth（UID 766339）
- 发布时间：2025-06-01 12:39
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/uj0tlcwf

## 分析

[双倍经验。](https://www.luogu.com.cn/problem/P5179)

这里先把方法列出来：

以题目中第五组样例为例演示一遍步骤想必各位就明白了。

解：

$$
\begin{gathered}
\frac{40}{191}<\frac p q<\frac {71}{226}\\
\frac{226}{71}<\frac q p<\frac{191}{40}\\
\frac{226-3\times 71}{71}<\frac {q-3p}{p}<\frac{191-3\times 40}{40}\\
r\leftarrow q-3p\\
\frac{13}{71}<\frac{r}{p}<\frac{71}{40}
\end{gathered}
$$

此时左边为真分数，右边为假分数，所以直接取 $p=r=1$，倒推得 $q=4$。

具体的步骤是：

- 先把左右化为假分数（即取倒数）。
- 分离常数，递归。
- 当等式左边为真分数，右边为假分数时停止。

---

方法的证明如下：

依题意得，最终分数 $\frac p q$ 满足 $\frac a b<\frac p q<\frac c d$ 且 $q$ 最小，结论：必定有一组 $q$ 最小的解使得不存在 $\frac a b<\frac x y<\frac c d$ 满足 $x<p$。

证明：$\frac a b<\frac x y<\frac x q<\frac p q<\frac c d$，所以此时我们将最终答案更改为 $\frac x q$ 这个结论就成立了。

这个结论说明了 $q$ 最小和 $p$ 最小等价。

我们接下来使用数学归纳法证明递归求解的正确性。

结束步骤（即左边小于 $1$，右边大于等于 $1$）的正确性显然。

我们注意到在上述递归过程中的反复取倒数保证了最终答案 $\frac p q$ 一定在题目的 $[\frac a b,\frac c d]$ 范围内。其次，每次递归（取倒数，分离常数）的过程中必定是 $p,q$ 中有一个不变（即不使用新的字母代替），那么因为每一个过程中都满足分母最小等价分子最小，所以只要最后一次递归求出的结果满足这个条件，每一步回溯到上一次递归前总有分子或者分母是最小的，此时我们一直回溯到最初的那一步也能保证分子和分母是最小的。

## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
void solve(int a,int b,int c,int d,int &p,int &q)
{
	if(a<b&&c>d) p=1,q=1;
	else
	{
		solve(d%c,c,b-(d/c)*a,a,q,p);
		q+=d/c*p;
	}
}
signed main()
{
	int a,b,c,d,p,q,t;
	cin>>t; 
	while(t--)
	{
		cin>>a>>b>>c>>d;
		solve(a,b,c,d,p,q);
		cout<<q<<'\n';
	}
	return 0;
}

---

### 题解 3：AT_abc408_g [ABC408G] A/B < p/q < C/D

- 作者：Rigel（UID 602458）
- 发布时间：2026-01-13 13:35
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/y6x5bpl3

[Stern-Brocot 树](https://www.luogu.com.cn/article/d00rqyvj) 板子题。

---

考虑在 Stern-Brocot 树上二分。

初始时左边界为 $\dfrac{0}{1}$，右边界为 $\dfrac{1}{0}$，分别代表 $0$ 与 $+\infin$。

设当前 $\dfrac{a}{b}\le\dfrac{A}{B}<\dfrac{C}{D}\le\dfrac{c}{d}$。

向右子结点连续移动 $k$ 次后，左边界收缩至 $\dfrac{a+kc}{b+kd}$。

而 $\dfrac{a+kc}{b+kd}\le\dfrac{A}{B}$，解得 $k\le\dfrac{bA-aB}{cB-dA}$。

向左子结点连续移动 $k$ 次后，右边界收缩至 $\dfrac{ka+c}{kb+d}$。

而 $\dfrac{C}{D}\le\dfrac{ka+c}{kb+d}$，解得 $k\le\dfrac{cD-dC}{bC-aD}$。

当 $\dfrac{A}{B}<\dfrac{a+c}{b+d}<\dfrac{C}{D}$ 时终止二分，此时 $b+d$ 即为所求的 $q$。

根据 Stern-Brocot 树的性质可知这个 $q$ 最小。

---

Code。注意开 `__int128`。

```cpp line-numbers
#include<bits/stdc++.h>
#define int __int128

using namespace std;

int T;

int A,B,C,D;

inline int read(){
	int ret=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9')ret=ret*10+(ch&15),ch=getchar();
	return ret*f;
}

inline void write(int x){
	if(x>=10)write(x/10);
	putchar(x%10+'0');
}

void _solve(){
	A=read(),B=read(),C=read(),D=read();
	int a=0,b=1,c=1,d=0;
	bool f=1;
	while(!(A*(b+d)<B*(a+c)&&D*(a+c)<C*(b+d))){
		if(f){
			int k=(b*A-a*B)/(c*B-d*A);
			if(!k){f^=1;continue;}
			a+=k*c;
			b+=k*d;
		}else{
			int k=(c*D-d*C)/(b*C-a*D);
			c+=k*a;
			d+=k*b;
		}
		f^=1;
	}
	write(b+d);
	printf("\n");
}

signed main(){
	T=read();
	while(T--)_solve();
	return 0;
}
```

---

### 题解 4：【3】题解：AT_abc408_g [ABC408G] A/B < p/q < C/D【数学】【类欧几里得】

- 作者：ExFish（UID 1285208）
- 发布时间：2025-06-04 16:47
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/nt1iu0ss

怎么说，又是一道类欧？

只不过这个东西跟我们类欧的函数不太一样，考虑类欧的思想，进行辗转相除。

是这么一个东西，原式满足不等式：

$$
\frac{a}{b}<\frac{p}{q}<\frac{c}{d}
$$

取倒数：

$$
\frac{d}{c}<\frac{q}{p}<\frac{b}{a}
$$

分离常数，设 $v=\lfloor \frac{d}{c} \rfloor $：

$$
\frac{d-cv}{c}<\frac{q-vp}{p}<\frac{b-va}{a}
$$

其实就是：

$$
\frac{d\bmod c}{c}<\frac{q-vp}{p}<\frac{b-va}{a}
$$

递归，我们发现：

$a<b$ 且 $c>d$ 时，满足：

$$
\frac{a}{b}<1<\frac{c}{d}
$$

那么取 $p=1,q=1$。

本质就是递归到这个状态。

然后我们可以考虑逆推，每一次都有调换。

最后输出答案 $q$ 即可。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int T;
void gcd(int a,int b,int &p,int &q,int c,int d){
	if(a<b&&c>d)
		p=1,q=1;
	else{
		gcd(d%c,c,q,p,b-(d/c)*a,a);
		q+=(d/c)*p;
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>T;
	while(T--){
		int a,b,c,d;
		cin>>a>>b>>c>>d;
		int p,q;
		gcd(a,b,p,q,c,d);
		cout<<q<<"\n";
	}
}
```

代码跟上面一样，我就不过多赘述了。

但是求答案有必要讲一下，为什么要加回来呢？

我们倒推时其实不知道 $p$，$q$ 的值，只有倒推回来时才知道上一步的值，所以要加回 $vp$，才是原本 $q$ 的值。

综上，此题难度是小学数学题。

---

感谢管理提醒！

但是我们发现题目还给了一个限制：**要让 $q$ 最小。**

由于逆推的原因，我们发现我们已经满足了 $p$ 最小。

我们考虑证明 $p$ 最小时 $q$ 最小。

证明：

设已经求出的最小解为 $\frac{p}{q}$。

我们知道当 $q>1$ 可满足：$\frac{p}{q}<\frac{p}{q-1}<\frac{p+1}{q-1}$。

若 $\frac{p+1}{q-1}$ 且 $q>1$ 符合原式，那么存在一个解为 $\frac{p}{q-1}$，那么不满足 $\frac{p}{q}$ 为最小解。

我们注意到前提条件 $q>1$，但是 $q=1$ 时满足已经最小了。

所以我们发现当 $q$ 最小了，那么 $p$ 就最小。

同理可得 $p$ 最小时 $q$ 最小，综上 $p$ 最小时 $q$ 最小。

---

### 题解 5：题解：AT_abc408_g [ABC408G] A/B < p/q < C/D

- 作者：MattL（UID 340502）
- 发布时间：2025-06-04 13:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/9jk9weur

[本题链接](https://www.luogu.com.cn/problem/AT_abc408_g)

[原题链接](https://www.luogu.com.cn/problem/P5179)

---
观察题目，要使 $\displaystyle \frac{A}{B}<\displaystyle \frac{p}{q}<\displaystyle \frac{C}{D}$ 成立。代数不好观察，我们带入第 2 个样例：

$$\displaystyle \frac{5}{2}<\displaystyle \frac{p}{q}<\displaystyle \frac{8}{3}$$

我们自然而然地想到要把假分数化真分数，操作后等价于原式，即：

$$\displaystyle \frac{1}{2}+2<\displaystyle \frac{p-2q}{q}+2<\displaystyle \frac{2}{3}+2$$

$$\displaystyle \frac{1}{2}<\displaystyle \frac{p-2q}{q}<\displaystyle \frac{2}{3}$$

我们发现这样操作完之后，分子分母都变小了，我们尝试能不能递归下去直到某一个临界。

接下来就是本题最重要的一步，**取倒数**，当然取倒数后大小关系相反，变形如下：

$$\displaystyle \frac{3}{2}<\displaystyle \frac{q}{p-2q}<\displaystyle \frac{2}{1}$$

令 $p'=p-2q$，如下：

$$\displaystyle \frac{3}{2}<\displaystyle \frac{q}{p'}<\displaystyle \frac{2}{1}$$

接下来操作同上：

$$\displaystyle \frac{1}{2}<\displaystyle \frac{q-p'}{p'}<\displaystyle \frac{1}{1}$$

$$\displaystyle \frac{1}{1}<\displaystyle \frac{p'}{q-p'}<\displaystyle \frac{2}{1}$$

$$\displaystyle \frac{1}{1}<\displaystyle \frac{p'}{q'}<\displaystyle \frac{2}{1}$$

$$\displaystyle \frac{0}{1}<\displaystyle \frac{p'-q'}{q'}<\displaystyle \frac{1}{1}$$

$$\displaystyle \frac{1}{1}<\displaystyle \frac{q'}{p'-q'}<\displaystyle \frac{1}{0}$$

此时 $\displaystyle \frac{1}{0}=+\infty$，$\displaystyle \frac{q'}{p'-q'}=2$ 即使最优解。然后回溯回去即可。

---

但是这就做完了吗？

我们发现取倒数后，分母最小被我们改成了分子最小，我们需要证明**分子最小的前提下分母最小，等同于分母最小的前提下分子最小**。

我们假设递归得到的答案（即分子最小的前提下分母最小）满足 $\displaystyle \frac{A}{B}<\displaystyle \frac{p}{q}<\displaystyle \frac{C}{D}$，我们需要证明 $\displaystyle \frac{A}{B}<\displaystyle \frac{p+1}{q-1}<\displaystyle \frac{C}{D}$ 不成立。（这里证明了 $1$，若不成立则换成其它大于 $1$ 的整数显然不成立。）

我们发现：

$$\displaystyle \frac{A}{B}<\displaystyle \frac{p}{q}<\displaystyle \frac{p}{q-1}<\displaystyle \frac{p+1}{q-1}<\displaystyle \frac{C}{D}$$

或者：

$$\displaystyle \frac{A}{B}<\displaystyle \frac{p}{q}<\displaystyle \frac{p+1}{q}<\displaystyle \frac{p+1}{q-1}<\displaystyle \frac{C}{D}$$

显然不满足我们对 $\displaystyle \frac{p}{q}$ 的定义，证毕。

---
对于边界：

- 若满足 $\displaystyle \frac{A}{B}<\displaystyle \frac{p}{q}<\displaystyle \frac{C}{0}$ 的形式，因为 $\displaystyle \frac{C}{0}=+\infty$，则取 $\displaystyle \frac{p}{q}=\lfloor\displaystyle \frac{A}{B} \rfloor+1$ 即可。
- 若满足 $\lfloor\displaystyle \frac{A}{B} \rfloor+1\leq\lceil\displaystyle \frac{C}{D} \rceil-1$，那么我们一定能取出一个整数，整数的分母为 $1$ 显然最优，故直接选择 $\displaystyle \frac{p}{q}=\lfloor\displaystyle \frac{A}{B} \rfloor+1$ 即可。（注意代码中 $\lceil\displaystyle \frac{C}{D} \rceil-1$ 可表示为 $\lfloor\displaystyle \frac{C-1}{D} \rfloor$ 避免小数误差）

---

递归：

$$\displaystyle \frac{A}{B}<\displaystyle \frac{p}{q}<\displaystyle \frac{C}{D}$$

$$\displaystyle \frac{A\bmod B}{B}<\displaystyle \frac{p-q\times\lfloor\displaystyle \frac{A}{B} \rfloor}{q}<\displaystyle \frac{C-D\times\lfloor\displaystyle \frac{A}{B} \rfloor }{D}$$

$$\displaystyle \frac{D}{C-D\times\lfloor\displaystyle \frac{A}{B} \rfloor }<\displaystyle \frac{q}{p-q\times\lfloor\displaystyle \frac{A}{B} \rfloor}<\displaystyle \frac{B}{A\bmod B}$$

回溯时记得变回假分数，加上 $\lfloor\displaystyle \frac{A}{B} \rfloor$。

---

代码：

注意用 `__int128`。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define mkp make_pair
#define LL __int128
void write(__int128 x){
	if(x<10)putchar(x+'0');
	else write(x/10),putchar(x%10+'0');
}
pair<LL,LL> calc(LL a,LL b,LL c,LL d){
	if(d==0)return mkp(a/b+1,1);
	if((c-1)/d>=a/b+1)return mkp(a/b+1,1);
	pair<LL,LL> tmp=calc(d,c-a/b*d,b,a%b);
	return mkp(tmp.second+a/b*tmp.first,tmp.first);
}
int main(){
    int T;cin>>T;
	while(T--){
		long long a,b,c,d;
		cin>>a>>b>>c>>d;
		write(calc(a,b,c,d).second);puts("");
	}
    return 0;
}
```

---

### 题解 6：[ABC408G] A/B < p/q < C/D

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-01-28 11:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/11hve7r9

[**或许更好的阅读体验。**](https://www.cnblogs.com/rgw2010/p/19525731)

[**前置知识。**](https://www.luogu.com.cn/article/dv07cla2)

怎么题解区的 Stern-Brocot 树怎么都在递归去做，来一篇 Stern-Brocot 树的依靠树性质的单 $\log$ 做法。

### 思路：

首先看看 Stern-Brocot 树的图：

![来自 Oi-wiki](https://oi-wiki.org/math/number-theory/images/stern-brocot-tree.svg)

显然这是一颗二叉搜索树，考虑 $\frac{a}{b}, \frac{c}{d}$ 在树上的关系，分讨一下：

- 令 $\frac{x}{y} = \operatorname{LCA}(\frac{a}{b}, \frac{c}{d})$。

- 若 $\frac{x}{y} \ne \frac{a}{b}$ 且 $\frac{x}{y} \ne \frac{c}{d}$：即 $\frac{a}{b}$ 与 $\frac{c}{d}$ 分别在 $\frac{x}{y}$ 的左右儿子的子树中，说明必然 $\frac{a}{b} < \frac{x}{y} < \frac{c}{d}$，考虑证明 $\frac{x}{y}$ 就是最优答案；显然的，$\frac{x}{y}$ 子树内的分数 $\frac{x'}{y'}$ 必然满足 $x' \ge x, y' \ge y$（因为都是以 $\frac{x}{y}$ 为基础合并出来的），于是子树内满足条件的没有 $\frac{x}{y}$ 优；而子树外的显然不可能在 $(\frac{a}{b}, \frac{c}{d})$ 之间。

- 否则 $\frac{a}{b}$ 与 $\frac{c}{d}$ 在一条链上，这里只说 $\frac{c}{d}$ 是其 $\operatorname{LCA}$ 的情况，另一种对称类似即可：显然 $\frac{a}{b}$ 在 $\frac{c}{d}$ 的左儿子 $lson$ 子树中，那么直接选左儿子作为 $\frac{p}{q}$ 行吗？不行，因为若 $\frac{a}{b}$ 在 $lson$ 的右子树内，那么就不满足条件了，所以再分讨一下：

  - 若 $\frac{a}{b}$ 在 $lson$ 的左子树内：那么 $lson$ 是最优的，证明类似。
 
  - 否则 $\frac{a}{b} = lson$ 或者在 $lson$ 的右子树内怎么办？容易想到，考虑 $\frac{a}{b}$ 的位置，从 $lson$ 出发后一直往右跳，直到 $\frac{a}{b}$ 在当前点左子树中或者等于当前点：
 
    - 若 $\frac{a}{b}$ 等于当前点：那么最优的是 $\frac{a}{b}$ 的右儿子。
   
    - 否则 $\frac{a}{b}$ 在当前点的左子树中：那么最优的就是当前点。
   
大家可以自己手摸感受一下。

于是直接在应用 Stern-Brocot 树模版，找到 $\operatorname{LCA}$ 与找对应路径等；时间复杂度为 $O(T \log w)$。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define int long long
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define lowbit(x) x & (-x)
#define fi first
#define se second
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
#define mkp(x, y) make_pair(x, y)
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
bool Begin;
inline ll read(){
	ll x = 0, f = 1;
	char c = getchar();
	while(c < '0' || c > '9'){
		if(c == '-')
			f = -1;
		c = getchar();
	}
	while(c >= '0' && c <= '9'){
		x = (x << 1) + (x << 3) + (c ^ 48);
		c = getchar();
	}
	return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
		write(x / 10);
	putchar(x % 10 + '0');
}
inline pair<int, int> getLR(vector<pair<char, int>> s){
	int len = s.size();
	int m = 0, n = 1, m_ = 1, n_ = 0;
	for(int i = 0; i < len; ++i){
		if(s[i].fi == 'L')
			m_ = s[i].se * m + m_, n_ = s[i].se * n + n_;
		else
			m = m + s[i].se * m_, n = n + s[i].se * n_;
	}
	return mkp(m + m_, n + n_);
}
inline vector<pair<char, int>> backLR(int m, int n){
	vector<pair<char, int>> ans;
	while(m && n && m != n){
		if(m < n){
			if(n % m == 0)
				ans.push_back({'L', n / m - 1});
			else
				ans.push_back({'L', n / m});
			n = n % m;
		}
		else{
			if(m % n == 0)
				ans.push_back({'R', m / n - 1});
			else
				ans.push_back({'R', m / n});
			m = m % n;
		}
	}
	return ans;
}
inline pair<int, int> getkfa(int m, int n, int k){
	auto V = backLR(m, n);
	int sum = 0, len = V.size();
	for(int i = 0; i < len; ++i)
		sum += V[i].se;
	if(sum < k)
		return mkp(-1, -1);
	vector<pair<char, int>> fa;
	for(int i = 0; i < len; ++i){
		if(!k)
			break;
		if(V[i].se <= k){
			fa.push_back(V[i]);
			k -= V[i].se;
		}
		else{
			fa.push_back(mkp(V[i].fi, k));
			k = 0;
		}
	}
	return getLR(fa);
}
inline pair<pair<int, int>, pair<int, int>> range(int p, int q){
	auto s = backLR(p, q);
	int len = s.size();
	int m = 0, n = 1, m_ = 1, n_ = 0;
	for(int i = 0; i < len; ++i){
		if(s[i].fi == 'L')
			m_ = s[i].se * m + m_, n_ = s[i].se * n + n_;
		else
			m = m + s[i].se * m_, n = n + s[i].se * n_;
	}
	return mkp(mkp(m, n), mkp(m_, n_));
}
inline pair<int, int> getlca(int a, int b, int c, int d){
	auto A = backLR(a, b), B = backLR(c, d);
	int s1 = 0, s2 = 0;
	for(auto v : A)
		s1 += v.se;
	for(auto v : B)
		s2 += v.se;
	if(s1 < s2){
		swap(a, c), swap(b, d);
		swap(A, B);
	}
	vector<pair<char, int>> lca;
	int j = 0;
	for(int i = 0; i < (int)A.size(); ++i){
		int s = A[i].se;
		while(j < (int)B.size() && s){
			if(B[j].fi != A[i].fi)
				break;
			if(B[j].se <= s){
				s -= B[j].se;
				++j;
			}
			else{
				B[j].se -= s;
				s = 0;
			}
		}
		if(j == (int)B.size() || s){
			lca.push_back(mkp(A[i].fi, A[i].se - s));
			break;
		}
		lca.push_back(A[i]);
	}
	return getLR(lca);
}
inline int getdep(int m, int n){
	int sum = 0;
	auto V = backLR(m, n);
	for(auto t : V)
		sum += t.se;
	return sum;
}
int T, a, b, c, d, p, q, len, x, k;
char C;
signed main(){
	T = read();
	while(T--){
		a = read(), b = read(), c = read(), d = read();
		int d1 = __gcd(a, b), d2 = __gcd(c, d);
		a /= d1, b /= d1, c /= d2, d /= d2;
//		cerr << a << ' ' << b << ' ' << c << ' ' << d << '\n';
		auto t = getlca(a, b, c, d);
		int depa = getdep(a, b), depb = getdep(c, d);
//		cerr << depa << ' ' << depb << '\n';
		if(t.fi == c && t.se == d){
			if(depb + 1 == depa){
				auto V = backLR(a, b);
				V.push_back(mkp('R', 1));
				t = getLR(V);				
//				cerr << "AA\n";
			}
			else{
				auto V = backLR(c, d);
				V.push_back(mkp('L', 1));
				t = getLR(V);
				if((__)t.fi * b < (__)a * t.se){
					int x = 0;
					if(V.size() == 1 || (V[V.size() - 2].fi == 'R'))
						x = V.size();
					else
						x = V.size() - 1;
					V = backLR(a, b);
					if((int)V.size() == x + 1)
						V.push_back(mkp('R', 1));
					else{
						while((int)V.size() > x + 1)
							V.pop_back();						
					}
					t = getLR(V);
					
				}
//				cerr << "AB\n";
			}
		}
		else if(t.fi == a && t.se == b){
			if(depa + 1 == depb){
				auto V = backLR(c, d);
				V.push_back(mkp('L', 1));
				t = getLR(V);
//				cerr << "BA\n";
			}
			else{
				auto V = backLR(a, b);
				V.push_back(mkp('R', 1));
				t = getLR(V);
				if((__) t.fi * d > (__) c * t.se){
					int x = 0;
					if(V.size() == 1 || (V[V.size() - 2].fi == 'L'))
						x = V.size();
					else
						x = V.size() - 1;
					V = backLR(c, d);
					if((int)V.size() == x + 1)
						V.push_back(mkp('L', 1));
					else{
						while((int)V.size() > x + 1)
							V.pop_back();						
					}
					t = getLR(V);					
				}
			}
		}
		write(t.se);
		putchar('\n');
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc408_g [ABC408G] A/B < p/q < C/D

- 作者：xuanfeng101（UID 1390034）
- 发布时间：2025-06-02 16:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ogoax0et

## 前置芝士
[连分数](https://oi-wiki.org/math/number-theory/continued-fraction/)，[相似原题](https://www.luogu.com.cn/problem/P5179)

## 题解
~~首先默认已经享用了连分数这个芝士~~，那我们可以将题目中的 $\frac{A}{B}$ 与 $\frac{C}{D}$ 用连分数形式表示为 $ra_n=[x_0,x_1,\dots,x_n=1]$ 与 $rb_m=[y_0,y_1,\dots,y_m=1]$（这里采用非标准表示形式，即末尾为1）。

那么从前到后遍历，若对于一位 $i$ 有 $x_i=y_i$，说明两数此时**整数部分一样**，那么此时对于 $\frac{p}{q}$ 该**位置也必须与其一致**，因此我们可以同时减去整数部分并求倒数**剔除**当前的 $x_i$ 与 $y_i$ 就可以得到下一项 $x_{i+1}=\frac{1}{rx_i-x_i}$ 与 $y_{i+1}=\frac{1}{ry_i-y_i}$ 继续递归下去。

直到 $x_i \ne y_i$ 那么我们将两项同时减去 $x_i$，则有此时 $\frac{A}{B}<1$ 并且 $\frac{C}{D}>1$ 那么直接令此时 $\frac{p}{q}=1$ 即为最优解，再递归回去求答案即可。

**补充说明**：
由连分数性质可知，连分数越短，分母越小。假设连分数长度为 $n$ 增加一位到第 $n + 1$ 位且该位为 $\frac{p}{q}$，那么此时局部有 $\frac{q}{qa_n + p}$ 因为 $p$ 与 $q$ 互质，所以此时上下不能约分分母必然增大，递归向上同理可得。 

当我们找到最长前缀 $l$ 满足 $[x_0,x_1,\dots,x_l]$ $=$ $[y_0,y_1,\dots,y_l]$ 并且 此时 $x_{l + 1} \ne y_{l + 1}$ 则此时对于第 $l + 1$ 项记为 $z_{l + 1}$，有 $x_{l + 1} < z_{l + 1} < y_{l + 1}$，这里不难得出最后一位尽可能小分母才会尽可能小，那么最优解 $z_{l + 1} = x_{l + 1} + 1$。



## 时间复杂度
$O(T\log V)$

## Code
```cpp
#include <bits/stdc++.h>
#define x first
#define y second
#define int long long
using namespace std;
int a, b, c, d;
pair<int, int> get(int a, int b, int c, int d)
{
    if (a < b && c > d) return {1, 1};
    pair<int, int> res = get(d % c, c, b - (d / c) * a, a);
    swap(res.x, res.y);
    res.y += res.x * (d / c);
    return res;
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    while (cin >> a >> b >> c >> d)
    {
        auto res = get(a, b, c, d);
        cout << res.x << '/' << res.y << endl;
    }
    return 0;
}
```

---

### 题解 8：AT408 G

- 作者：Chase12345（UID 946909）
- 发布时间：2025-06-01 13:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/smslzsrm

类欧几里得算法。

两个分数逐渐逼近，直到差距足够小，取到答案。具体而言，首先特判部分看代码。其次，普通处理。

如果两边都是假分数，则不等式左右两边和中间都请修改为真分数。但是请注意，如果两边都是真分数，我们会取倒数，这样使得不等号两边变成假分数。同样处理手段，直到中间只剩整数。
```cpp
#include <bits/stdc++.h>
using namespace std;
using i64 = long long;

void solve(i64 a, i64 b, i64 c, i64 d, i64 &p, i64 &q) {
	if (a < b && c > d)
		p = 1, q = 1;
	else {
		solve(d % c, c, b - (d / c) * a, a, q, p);
		q += (d / c) * p;
	}
}

int main() {
	int T;
	cin >> T;
	while (T--) {
		i64 a, b, c, d, p, q;
		cin >> a >> b >> c >> d;
		solve(a, b, c, d, p, q);
		cout << q << '\n';
	}
	return 0;
}
```
证明，我考虑归纳法：
> 基例：当 $\frac{a}{b}<1$ 且 $\frac{c}{d}>1$ 时，$\frac{1}{1}$ 唯一满足，显然正确。不难发现，这里最小化了 $p$ 和 $q$。
>
> 若 $\frac{a}{b}$ 和 $\frac{c}{d}$ 都是假分数，设 $k=\left \lfloor\frac{a}{b}\right \rfloor=\left \lfloor\frac{c}{d}\right \rfloor$，可以将原问题转为 $\frac{a-kb}{b}$ 和 $\frac{c-kd}{d}$，递归地找到 $\frac{p'}{q'}$ 满足条件，然后 $\frac{p}{q}=\frac{p'+kq'}{q'}$，由于 $q'$ 为 $\min$，所以 $q$ 也为 $\min$。
>
> 若 $\frac{a}{b}$ 和 $\frac{c}{d}$ 都是真分数，取倒数后都是假分数。递归地找到 $\frac{q'}{p'}$ 满足条件，然后 $\frac{p}{q}=\frac{p'}{q'}$，由于 $p'$ 为 $\min$，所以 $q=p'$ 为 $\min$。

由于每次递归要么分母保持不变（真分数情况），要么问题规模严格减小（假分数情况），算法会终止于基例。所以，$p$ 和 $q$ 都会被最小化。

---

### 题解 9：AT_abc408_g [ABC408G] A/B < p/q < C/D 题解

- 作者：linjunye（UID 745970）
- 发布时间：2025-06-06 22:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vn2v9iqy

其实这是一道原题，详情见 [P5179](https://www.luogu.com.cn/problem/P5179)。

首先看到这道题的第一眼，一般都是二分吧……那么我们来想一下：

它要求 $q$，那么我们二分 $p$，那么式子可以变成 $q<\frac{B}{A}\times p$ 和 $q>\frac{D}{C}\times p$。因为 $p$ 是整数，所以我们能确定右边界为 $\lfloor\frac{Bp}{A}\rfloor$，左边界为 $\lceil\frac{Dp}{C}\rceil$，只要判断左边界不大于右边界即可。

但是，**这是错的**。你可以试试第一组数据下 $p$ 为 $1$ 至 $10$ 的情况，你会惊喜的发现它不单调！

原因很简单，左边界为上取整，如果它正好比 $x$ 大一点点，那么左边界为 $x+1$，这时候可能大于右边界。

那么怎么做呢？首先你需要发现如果要求 $q$，那么 $p$ 也一定要求，然后你就要想怎么去求。

如果学过类欧的话，应该不难想到类欧的策略。如果不会也没关系，不影响我们的推导。

首先我们先考虑边界情况 $p=q=1$。这个时候，$\frac{A}{B}<1$，$\frac{C}{D}>1$。不难得出 $A<B$ 且 $C>D$ 的时候是这样的。

然后我们就想通过多次变换，使得 $A<B$ 且 $C>D$。

这里有一个很巧妙的思路：将我们的 $\frac{A}{B}$ 和 $\frac{C}{D}$ 全取倒数，那么限制条件就能变成 $\frac{D}{C}<\frac{q}{p}<\frac{B}{A}$。这时候如果 $\frac{D}{C}>1$，我们就统一减去 $\lfloor\frac{D}{C}\rfloor$。这么一直做，我们就能得出正解啦！

为什么这个是对的呢？那么我们要证明当要求 $q$ 小的时候，$p$ 同时会变小（或要求 $p$ 小的时候，$q$ 同时会变小）。证明如下：

考虑反证法，假设我们让分母更小时，分子要变大。那么我们应当存在另一个符合条件的分数 $\frac{x}{y}$，满足 $x>p$ 且 $y<q$。那么 $\frac{x}{y}<\frac{p}{y}<\frac{p}{q}$，显然 $\frac{p}{y}$ 更优（分子和分母均更小）。

或者我们让分子更小时，分母要变大。那么我们应当存在另一个符合条件的分数 $\frac{x}{y}$，满足 $x<p$ 且 $y>q$。那么 $\frac{x}{y}>\frac{x}{q}>\frac{p}{q}$，显然 $\frac{x}{q}$ 更优（分母和分子均更小）。

这两个假设与结论均矛盾，所以我们让分母（或分子）变小时，分子（或分母）也会变小。证毕。

代码如下：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
void cal(int a,int b,int c,int d,int &A,int &B){
	if(a<b&&c>d){
		A=B=1;
		return;
	}
	cal(d%c,c,b-(d/c)*a,a,B,A);// d-(d/c)*c=d%c
	B+=(d/c)*A;
	return;
}
int a,b,c,d,A,B;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
    int T=1;
    cin>>T;
	while(T--){
        cin>>a>>b>>c>>d;
		A=B=0;
		cal(a,b,c,d,A,B);
		cout<<B<<"\n";
	}
	return 0;
}
```

但是这样做复杂度真的优秀吗？你可以根据代码，这么感性理解：首先考虑 $C$ 和 $D$ 的变化，发现它们先被辗转相除（也就是代码中的 `d%c,c`），然后第二轮我们不管，然后第三轮再次被辗转相除了一下……这其实就是求最大公约数的思路！不难得出辗转相除法的复杂度为 $O(\log n)$，那么总复杂度也不会很高。

---

