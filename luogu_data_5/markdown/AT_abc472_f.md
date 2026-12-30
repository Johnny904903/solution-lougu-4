# AT_abc472_f [ABC472F] Centroid of a Slice

- 难度：提高+/省选−（difficulty=5）
- 标签：计算几何, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc472_f

## 题目描述

在 $xy$ 平面上有一个凸 $N$ 边形 $P$。$P$ 的顶点按照逆时针方向编号为 $1,2,\dots,N$，第 $i$ 个顶点的坐标为 $(x_i, y_i)$。

你需要回答 $Q$ 个问题。

对于第 $j$ 个问题，会给出两个不同的顶点 $u_j$ 和 $v_j$。这里，$u_j$ 和 $v_j$ 在 $P$ 的边界上不是相邻的顶点。

连接顶点 $u_j$ 和 $v_j$ 的线段会将 $P$ 分成两个多边形；记 $P'$ 为从顶点 $u_j$ 指向顶点 $v_j$ 的有向直线右侧的那个多边形。请你求出 $P'$ 的几何中心坐标（即把多边形内部看作均匀薄板时的质心坐标）。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $Q$  
> $x_1$ $y_1$  
> $x_2$ $y_2$  
> $\vdots$  
> $x_N$ $y_N$  
> $u_1$ $v_1$  
> $u_2$ $v_2$  
> $\vdots$  
> $u_Q$ $v_Q$

## 输出格式

输出 $Q$ 行。第 $j$ 行，设答案为坐标 $(p_j, q_j)$，请按 $p_j$ 和 $q_j$ 的顺序输出，两个数之间用一个空格隔开。

对于每个 $p_j$ 和 $q_j$，其与真值的绝对误差或相对误差不超过 $10^{-6}$ 时，答案即被认为是正确的。

## 样例

### 样例输入 #1

```text
5 4
4 1
1 3
-3 2
-1 -2
2 -1
2 4
5 3
1 4
4 2
```

### 样例输出 #1

```text
-1.000000000000000 1.000000000000000
0.864197530864198 1.209876543209877
0.198198198198198 0.828828828828829
1.391304347826087 0.434782608695652
```

### 样例输入 #2

```text
10 10
480451 142016
404696 274257
7097 390813
-134582 195390
-167108 143104
-359470 -180367
-406293 -273476
74335 -494832
486873 -391664
493159 -292349
5 8
8 6
5 2
5 1
10 3
1 7
3 5
2 5
4 9
1 8
```

### 样例输出 #2

```text
-167917.431926206833203 -207268.968943785114349
126221.026579795702381 -68771.715180365014040
111801.954824466955586 -124063.178438661167072
99590.935535112756283 -153792.378227918737825
321662.353363423237819 113722.100435559268610
43574.061369374611386 102411.022160871806300
-98197.666666666666667 243102.333333333333333
79984.488622522356481 269160.678085376751920
-3267.792578363696043 -210454.379232334372417
46257.363593155145794 -38546.483790939251583
```

## 提示

### 样例解释 1

对于第一个问题，$P'$ 为顶点 $(1,3),(-3,2),(-1,-2)$ 构成的三角形，其几何中心为 $(-1,1)$。

对于第二个问题，$P'$ 为顶点 $(2,-1),(4,1),(1,3),(-3,2)$ 构成的四边形，其几何中心为 $\left(\frac{70}{81},\frac{98}{81}\right)$。

### 数据范围

- $4 \leq N \leq 3 \times 10^4$
- $1 \leq Q \leq 2 \times 10^5$
- $|x_i|, |y_i| \leq 5 \times 10^5$
- $(x_1,y_1),(x_2,y_2),\dots,(x_N,y_N)$ 构成一个逆时针有序的凸多边形。
- $P$ 的每个内角都小于 $180$ 度。
- $1 \leq u_j, v_j \leq N$
- $u_j \neq v_j$
- $u_j$ 和 $v_j$ 在 $P$ 的边界上不相邻。
- 所有输入数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_abc472_f [ABC472F] Centroid of a Slice

- 作者：Bestart（UID 1062290）
- 发布时间：2026-08-22 21:43
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/srnnz5b7

不会多边形重心计算公式，现学一下吧。

哦怎么这么简单，这不前缀和一下做完了吗。

---

题目是按照逆时针给出的，而我们有一个针对点对按照逆时针/顺时针顺序的公式。

以下令 $(x_{n+1},y_{n+1})=(x_1,y_1)$。记 $P_i=(x_i,y_i)$。

记 $A_i=x_iy_{i+1}-y_ix_{i+1}$，即向量外积。$A_n=x_ny_1-y_nx_1$。

记多边形重心为 $(G_x,G_y)$，则有：

$$G_x=\frac{\sum S_i (x_i+x_{i+1})}{3\sum A_i}$$
$$G_y=\frac{\sum S_i (y_i+y_{i+1})}{3\sum A_i}$$

于是前缀和随便做一下完了。

---

以下是公式的证明。

对于内部没有洞的多边形，可以进行三角剖分，这里按原点 $(0,0)$ 对三角形进行剖分比较直观。

![](https://cdn.luogu.com.cn/upload/image_hosting/v3k3angh.png)

（用原点对红色三角形进行三角剖分）

因为三角形重心是中线交点，所以由 $(x_1,y_1),(x_2,y_2),(x_3,y_3)$ 构成的三角形的重心为 $(\frac{x_1+x_2+x_3}{3},\frac{y_1+y_2+y_3}{3})$。面积为向量外积的 $\frac{1}{2}$。

于是 $(x_i,y_i),(x_{i+1},y_{i+1})$ 与原点相连得到的三角形重心为 $(\frac{x_i+x_{i+1}}{3},\frac{y_i+y_{i+1}}{3})$。面积为 $\frac{1}{2}(x_iy_{i+1}-y_ix_{i+1})=\frac{1}{2}A_i$。根据物理学基本常识，按照（有符号）三角形面积对三角形重心进行加权得到平均数即为整体重心。于是完成了证明。

同理，也可以得到多边形面积为 $\displaystyle S=\frac{1}{2}\sum_{i=1}^n A_i$。

:::info[证明这个物理直觉]{open}

考虑一条线上的情况，二维空间中每一根轴都可以分别拆开算。

根据杠杆原理，若重心为 $t$，有 $n$ 个点 $x_1,x_2,\cdots,x_n$，质量分别为 $m_1,m_2,\cdots,m_n$，那么其代数和为 $0$。即：

$$
\sum_{i=1}^n (x_i-t)m_i=0
$$

叫代数和是因为 $x_i-t$ 有正负区别。

于是可以解得 $\displaystyle t=\frac{\sum_{i=1}^n x_im_i}{\sum_{i=1}^n m_i}$。就是 $x$ 按照 $m$ 加权的平均数。而二维平面可视为质点系，面积即可当作质量使用。

需要注意的是，这个公式与 $x_i,m_i$ 正负并无关系，所以 $x_i,m_i$ 存在负数时亦可使用。

你问我质量为什么是负数？杠杆可以往上拉，这里用质量只是一个类比，实际上这个“质量”往往指代的不是质量。

:::

Q1：原点剖出的三角形可能超出了这个多边形范围之外，为什么还能用它的面积来算？

A1：因为这是用向量外积得到的有符号三角形面积。容易感性理解，交换两个点对顺序后三角形面积符号会反向，所以从多边形上转一圈之后在多边形外的部分就抵消了。

也可以从代数角度审视。因为 $S_i=x_iy_{i+1}-y_ix_{i+1}=\lvert\overrightarrow{OP_i}\rvert\lvert\overrightarrow{OP_{i+1}}\rvert\sin\theta$，所以有：

- 当 $OP_i\to OP_{i+1}$ 为逆时针方向旋转时，$\theta\in[0^{\circ},180^{\circ})\Longrightarrow S_i\geq0$。
- 当 $OP_i\to OP_{i+1}$ 为顺时针方向旋转时，$\theta\in[180^{\circ},360^{\circ})\Longrightarrow S_i\leq0$。

此时带入原多边形面积，用上图来验证，你就可以发现外部面积被抵消，而重心公式基于代数和，所以也能够使用。

更严谨的，取多边形**内部**一点 $Q$。那么多边形面积为 $S=\sum_{i=1}^nS_{\triangle QP_iP_{i+1}}$。

而 $S_{\triangle QP_iP_{i+1}}=S_{\triangle OQP_i}+S_{\triangle OP_{i}P_{i+1}}+S_{\triangle OP_{i+1}Q}$，注意这里是代数和，而三角形是好证的，将几个三角形面积用公式拆开即可。

于是有：

$$
S=\sum_{i=1}^nS_{\triangle QP_iP_{i+1}}=\sum_{i=1}^n S_{\triangle OP_{i}P_{i+1}}+\sum_{i=1}^n S_{\triangle OQP_i}+\sum_{i=1}^n S_{\triangle OP_{i+1}Q}
$$

最后一项 $\sum_{i=1}^n S_{\triangle OP_{i+1}Q}$ 轮换一下变成 $\sum_{i=1}^n S_{\triangle OP_iQ}$。

我们有 $S_{\triangle OP_iQ}+S_{\triangle OQP_i}=0$（按定义拆开）。所以后两项抵消，那么得到：

$$
S=\sum_{i=1}^n S_{\triangle OP_{i}P_{i+1}}=\sum_{i=1}^n S_i
$$

因此可以用有符号三角形面积作为质量赋权。

代码倒很好写：

[AtCoder 提交记录](https://atcoder.jp/contests/abc472/submissions/78634920)。

```cpp
#include <bits/stdc++.h>
using namespace std ;
using ll = long long ;
using ldb = long double ;
const size_t MN = 1e6 + 10 ;
ll n , x[MN] , y[MN] , a[MN] , sa[MN] , sx[MN] , sy[MN] , m ;
signed main()
{
	cin .tie(0) -> sync_with_stdio(0) ;
	cin >> n >> m ;
	cout << fixed << setprecision(15) ;  // 保留 15 位小数
	for(int i = 1 ; i <= n ; ++ i)  cin >> x[i] >> y[i] ;
	for(int i = n+1 ; i <= n+n ; ++ i)  x[i] = x[i-n] , y[i] = y[i-n] ;  // 轮换一下多边形，方便查询
	for(int i = 1 ; i < n+n ; ++ i)  a[i] = x[i]*y[i+1]-y[i]*x[i+1] ;  // 计算 A_i
	for(int i = 1 ; i < n+n ; ++ i)  sx[i] = (x[i]+x[i+1])*a[i] ;  // 重心横坐标的分子
	for(int i = 1 ; i < n+n ; ++ i)  sy[i] = (y[i]+y[i+1])*a[i] ;  // 重心纵坐标的分子
	for(int i = 1 ; i < n+n ; ++ i)  sa[i] = sa[i-1] + a[i] ;
	for(int i = 1 ; i < n+n ; ++ i)  sx[i] += sx[i-1] ;
	for(int i = 1 ; i < n+n ; ++ i)  sy[i] += sy[i-1] ;  // 分别做前缀和
	for(int i = 1 , u , v ; i <= m ; ++ i) 
	{
		cin >> u >> v ;
		if(v < u)  v += n ;  // 有向线段右侧，轮换一下即可
		cout << (sx[v-1]+(x[v]+x[u])*(x[v]*y[u]-y[v]*x[u])-sx[u-1])*1.0l/(3.0l*(sa[v-1]+(x[v]*y[u]-y[v]*x[u])-sa[u-1])) << ' ' << (sy[v-1]+(y[v]+y[u])*(x[v]*y[u]-y[v]*x[u])-sy[u-1])*1.0l/(3.0l*(sa[v-1]+(x[v]*y[u]-y[v]*x[u])-sa[u-1])) << '\n' ;  // 套公式，注意这里需要将 (x_n,y_n) -> (x_1,y_1) 单独处理
	}
	solve() ;
	return 0 ;
}
```

---

### 题解 2：题解：AT_abc472_f [ABC472F] Centroid of a Slice

- 作者：GZXUEXUE（UID 1047598）
- 发布时间：2026-08-23 02:16
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ej2yzher

### 写在前面

![](https://cdn.luogu.com.cn/upload/image_hosting/wuvo641p.png)

请输入文本。

我说前面怎么能做得这么快，原来在这阴我一手。

### 前置知识 / 提示

阅读本题解前，你需要了解：

1. 鞋带公式（鞋带定理）及其原理，详见 [Link](https://www.bilibili.com/video/BV1M5411U7SB/)；
2. 多边形的形心及其求法，详见 [Link](https://baike.baidu.com/item/%E5%BD%A2%E5%BF%83?fromModule=lemma_search-box#6)。

你也可以根据这些独立思考一会儿，然后再看下面的题解哦！~~其实知道这些已经离做出来不远了。~~

### 题解

首先考虑先找到那个右侧的多边形点集。若 $u < v$ 就是 $u, u + 1, \dots, v - 1, v$ 这一段，否则就是 $u, u + 1, \dots, N, 1, 2, \dots, v - 1, v$ 这一段。因此我们考虑破环成链，即若 $u \ge v$，则 $v \gets v + n$。下文中默认 $v$ 是已经在此处修改过的值。

为叙述方便，下文中定义对于两个点 $p$ 和 $q$，$f(p,q) = x_p y_q - x_q y_p$。

由鞋带定理可知，该多边形面积的两倍 $2S = \sum\limits_{i=u}^{v-1}f(i,i + 1) + f(v,u)$。

然后代入多边形形心公式，题目要求的形心 $(g_x,g_y)$ 即为：

$$
\begin{align*}
g_x &= \dfrac{\sum\limits_{i=u}^{v-1}f(i,i + 1)(x_i + x_{i+1}) + f(v,u)(x_v + x_u)}{6S} \\
g_y &= \dfrac{\sum\limits_{i=u}^{v-1}f(i,i + 1)(y_i + y_{i+1}) + f(v,u)(y_v + y_u)}{6S}
\end{align*}
$$

看到 $\sum$ 就不难想到利用前缀和进行优化。

然后你就会惊奇的发现你做完了。

时间复杂度 $O(N + Q)$。

:::success[代码]

注意根据粗略估算发现需要用到 `__int128` 以及 `long double`。

端上赛时代码。

```cpp line-numbers
# include <iostream>
# define iL inline
# define ld long double
using namespace std;
const int N = 3e4 + 4;
int n,n_,q;
i128 x[N << 1],y[N << 1],pre1[N << 1],pre2[N << 1],pre3[N << 1];
iL void solve(){
    cin >> n >> q;
    n_ = n << 1;
    for (int i = 1;i <= n;i++){
        ll xx,yy;
        cin >> xx >> yy;
        x[i + n] = x[i] = xx,
        y[i + n] = y[i] = yy;
    }for (int i = 1;i <= n_;i++){
        i128 qwq = x[i] * y[i + 1] - x[i + 1] * y[i];
        pre1[i] = pre1[i - 1] + qwq,
        pre2[i] = pre2[i - 1] + (x[i] + x[i + 1]) * qwq;
        pre3[i] = pre3[i - 1] + (y[i] + y[i + 1]) * qwq;
    }while (q--){
        int u,v;
        cin >> u >> v;
        if (u > v) v += n;
        i128 ____ = x[v] * y[u] - x[u] * y[v],
             qwq1 = pre1[v - 1] - pre1[u - 1] + ____,
             qwq2 = pre2[v - 1] - pre2[u - 1] + ____ * (x[u] + x[v]),
             qwq3 = pre3[v - 1] - pre3[u - 1] + ____ * (y[u] + y[v]);
        printf("%.8Lf %.8Lf\n",qwq2 / (ld)3.00 / qwq1,qwq3 / (ld)3.00 / qwq1);
    }
}int main(){
    // ios::sync_with_stdio(0);
    // cin.tie(0),cout.tie(0);
    int ___ = 1;
    // cin >> ___;
    while (___--) solve();
    return 0;
}
```
:::

---

### 题解 3：题解：AT_abc472_f [ABC472F] Centroid of a Slice

- 作者：_Weslie_（UID 511959）
- 发布时间：2026-08-26 13:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y8nejvw8

鞋带定理？不存在的。

## 重心推导

首先我们知道三角形重心公式：

对于 $\triangle ABC$，若 $A(x_1,y_1),B(x_2,y_2),C(x_3,y_3)$，则有其重心

$$P(\dfrac{x_1+x_2+x_3}{3},\dfrac{y_1+y_2+y_3}{3})$$

考虑把这个公式推广到多边形，但很显然失败了。

所以我们考虑把多边形拆成若干个三角形处理。

我们假想一个物理情景：对每个三角形，我们从对这个三角形整体分析到把这个三角形想象成一个质点，其质量是其面积。

然后我们很显然能够把凸 $n$ 边形改成 $n-2$ 个质点，然后求这些质点的重心就只需要求个加权平均。具体地，设第 $i$ 个质点的重量是 $S_i$，坐标 $(x_i,y_i)$，则有这些质点的重心坐标公式：

$$(\dfrac{\sum\limits_{i=1}^n (S_ix_i)}{\sum\limits_{i=1}^n S_i},\dfrac{\sum\limits_{i=1}^n (S_iy_i)}{\sum\limits_{i=1}^n S_i})$$

那接下来我们只需要求出 $\sum\limits _{i=l}^rS_i$ 和 $\sum\limits _{i=l}^r(S_ix_i)$ 即可。

## 分块维护

这个容易想到用线段树维护，问题在于如果使用线段树，对于不同的询问 $(l,r)$，剖分出的三角形也会不同，无法直接使用线段树维护。

所以我们想到一些其他的快速维护区间问题的数据结构，加上这个题诡异的数据范围，想到分块。

那么我们考虑对以下的图的三角形，分类维护：

![](https://cdn.luogu.com.cn/upload/image_hosting/b20mu42f.png)

假设这一组询问是 $(2,10)$（$l=2,r=10$），对应到图上就是 $(B,J)$。

对于散块里的三角形 AE，我们直接用把它拆成点 $i$、点 $i+1$ 和点 $l$ 组成的三角形即可。无需在意 $i=l$ 的情况——这种情况面积为 $0$，相当于不存在。

对于 B 类三角形，我们发现它们是在块中间的三角形 $(i,i+1,l)$，其中 $i$ 与 $i+1$ 不在一个块内。因此我们直接暴力算，这一部分三角形个数是 $O(\sqrt{n})$ 的。

对于 C 类三角形，它们是 $(L_t,R_t,l)$，其中 $L_t$ 和 $R_t$ 是一个块的左右端点，这种三角形的个数也是 $O(\sqrt{n})$ 的。

对于 D 类三角形，它们是 $(i,i+1,R_t)$，这是一个块内的三角形，是可以在开始的时候就预处理出来面积和和 $S_ix_i$ 和的，块的个数是 $O(\sqrt{n})$ 的。

这样我们就能轻松的把这五类三角形分开计算了。总复杂度 $O(n\sqrt{n})$。

注意两个块中间一定会有 B 类三角形，别忘了算上。

## Code

::::success[Code]

```
#include<bits/stdc++.h>
using namespace std;
const int N=80005;
#define ld double
int len,blk[N],n,l[N],r[N],tot;
/*
l[i],r[i] 指一个块左右端点
blk[i] 指点 i 在哪个块里
*/
const ld eps=1e-10;
struct node{
    ld x,y;
}a[N];
node operator -(node a,node b) {
	return (node){a.x-b.x,a.y-b.y};
}
ld Xx(node xx,node yy){
	return xx.x*yy.y-xx.y*yy.x;
}
ld Ssx(node xx,node yy,node zz){
	return fabs(Xx(yy-xx,zz-xx));
}
ld avgx(node xx,node yy,node zz){
    return (xx.x+yy.x+zz.x)/3;
}
ld avgy(node xx,node yy,node zz){
    return (xx.y+yy.y+zz.y)/3;
}
ld S[N],Sx[N],Sy[N];int q;
int main(){
    scanf("%d%d",&n,&q);
    for(int i=1;i<=n;i++){
        scanf("%lf%lf",&a[i].x,&a[i].y);
        a[i+n]=a[i];
    }
    len=sqrt(n*2);n<<=1;
    for(int i=1;i<=n;i++){
        blk[i]=i/len+1;
        tot=blk[i];
        if(blk[i]!=blk[i-1]){
            l[blk[i]]=i;
        }
        r[blk[i]]=i;
    }
    for(int i=1;i<=n;i++){
        if(r[blk[i]]==i)continue;
        ld s=Ssx(a[i],a[i+1],a[r[blk[i]]]);s=fabs(s);
        S[blk[i]]+=s;
        Sx[blk[i]]+=s*avgx(a[i],a[i+1],a[r[blk[i]]]);
        Sy[blk[i]]+=s*avgy(a[i],a[i+1],a[r[blk[i]]]);
    }
    for(int lp,rp;q;q--){
        scanf("%d%d",&lp,&rp);if(lp>rp)rp+=(n>>1);
        int L=blk[lp],R=blk[rp];
        ld sumx=0,sumy=0,sums=0;
        if(L==R){
            for(int i=lp;i<rp;i++){
                ld s=Ssx(a[i],a[i+1],a[lp]);s=fabs(s);
                sums+=s;
                sumx+=s*avgx(a[i],a[i+1],a[lp]);
                sumy+=s*avgy(a[i],a[i+1],a[lp]);

            }
            printf("%.8lf %.8lf\n",sumx/sums,sumy/sums);
            continue;
        }//在一个块内
        for(int i=lp;i<=r[L];i++){
            ld s=Ssx(a[i],a[i+1],a[lp]);s=fabs(s);
            sums+=s;
            sumx+=s*avgx(a[i],a[i+1],a[lp]);
            sumy+=s*avgy(a[i],a[i+1],a[lp]);//A 类，i=r[L] 时，算是 B 类的一个
        }
        for(int i=l[R];i<rp;i++){
            ld s=Ssx(a[i],a[i+1],a[lp]);s=fabs(s);
            sums+=s;
            sumx+=s*avgx(a[i],a[i+1],a[lp]);
            sumy+=s*avgy(a[i],a[i+1],a[lp]);//E 类
        }
        for(int i=L+1;i<R;i++){
            sums+=S[i];sumx+=Sx[i];sumy+=Sy[i];//D 类
            ld s=Ssx(a[l[i]],a[r[i]],a[lp]);
            sums+=s;
            sumx+=s*avgx(a[l[i]],a[r[i]],a[lp]);
            sumy+=s*avgy(a[l[i]],a[r[i]],a[lp]);
            s=Ssx(a[l[i+1]],a[r[i]],a[lp]);//C 类
            sums+=s;
            sumx+=s*avgx(a[l[i+1]],a[r[i]],a[lp]);
            sumy+=s*avgy(a[l[i+1]],a[r[i]],a[lp]);//B 类
        }
        printf("%.8lf %.8lf\n",sumx/sums,sumy/sums);
    }
}
```
::::

---

### 题解 4：题解：AT_abc472_f [ABC472F] Centroid of a Slice

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-08-25 13:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ktkwxrws

# 题意

给定一堆点按逆时针方向组成多边形。每次给定两个点 $x$ 和 $y$，求从 $x$ 到 $y$ 逆时针途经的所有点组成的多边形重心坐标。多边形为均匀薄板。

# 做法

## 任意多边形重心

先考虑如何求任意多边形的重心。

先上结论，设 $n$ 个点的坐标用**向量**表示为 $a_{i}$，且 $a_{n+1}=a_1$，则：

- 定义叉乘（**返回数字**）$u\times v=x_uy_v-x_vy_u$。
- 则多边形面积 $S=\dfrac{|\sum_{i=1}^n (a_i\times a_{i+1})|}{2}$。
- 则多边形重心坐标 $c=\dfrac{\sum_{i=1}^n(a_i+a_{i+1})(a_i\times a_{i+1})}{6S}$。

## 证明（可跳过）

接下来进行证明，因为严谨证明须用二重积分等复杂知识，为方便理解这里仅为粗略证明。

### 步骤一：叉乘算面积

注意到叉乘 $u\times v=\dfrac{1}{2}|u||v|\sin \theta$ 就是原点、$u$ 和 $v$ 围成的三角形的有向面积。则叉乘算面积公式相当于用原点和每条边组成三角形，将有向面积加起来：![](https://cdn.luogu.com.cn/upload/image_hosting/e0sxp9im.png)绿色为正面积，红色为负面积。这样绕一圈，多边形外的部分都被抵消了，剩下的面积的绝对值正好就是原多边形的面积。

### 步骤二：重心公式

首先我们有三角形重心公式：$c=\dfrac{a_1+a_2+a_3}{3}$，这可以使用高中的向量知识来证明，这里不再赘述。

接下来发现均匀薄板多边形重心可粗略理解为多边形所有点坐标（向量）的**平均值**。

可以继续使用叉乘算面积的思路，把多边形剖分为 $n$ 个三角形。每个三角形再用三角形重心公式计算重心。由于三角形的面积可能不一样大，重心对多边形的贡献也因此不一样多，因此多边形的重心应为每个三角形以**面积**为权，**重心坐标（向量）的加权平均值**：

$$c=\dfrac{1}{S}\sum_{i=1}^n (\dfrac{a_i+b_i}{3})(\dfrac{a_i\times b_i}{2})$$ 化简即得原式。

## 回到原题

会了这个公式，这道题其实已经做完了。

破环成链，则询问的多边形即为原多边形的一个区间加上起点到终点的边。用前缀和即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define float long double
#define endl '\n'
using namespace std;
const int N=1000005;
int n,q;
const float eps=1e-9;
struct point{ // 向量（点）模板，* 为叉乘
	float x,y;
	point(){
		x=y=0;
	}
	point(float a,float b){
		x=a;
		y=b;
	}
	point(const complex<float>&b){
		x=b.real();
		y=b.imag();
	}
	operator complex<float>()const{
		return complex<float>(x,y);
	}
	point operator+(const point&b)const{
		return point(x+b.x,y+b.y);
	}
	point operator-(const point&b)const{
		return point(x-b.x,y-b.y);
	}
	point operator-()const{
		return point(-x,-y);
	}
	float operator*(const point&b)const{ // Cross Product
		return x*b.y-y*b.x;
	}
	point operator*(const float&b)const{
		return point(x*b,y*b);
	}
	float operator/(const point&b)const{ // Dot Product
		return x*b.x+y*b.y;
	}
	float len()const{
		return hypot(x,y);
	}
	point&operator+=(const point&b){
		return *this=*this+b;
	}
	point&operator-=(const point&b){
		return *this=*this-b;
	}
	point&operator*=(const float&b){
		return *this=*this*b;
	}
	point operator/(const float&b)const{
		return point(x/b,y/b);
	}
	point&operator/=(const float&b){
		return *this=*this/b;
	}
	bool operator==(const point&b)const{
		return x-b.x<=eps&&x-b.x>=-eps&&y-b.y<=eps&&y-b.y>=-eps;
	}
	bool operator!=(const point&b)const{
		return !((*this)==b);
	}
	operator bool()const{
		return ((*this)!=point());
	}
}a[N];
float p[N],sp[N],px[N],spx[N],py[N],spy[N],x[N],y[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++) cin>>a[i].x>>a[i].y,a[n+i]=a[i],x[n+i]=x[i]=a[i].x,y[n+i]=y[i]=a[i].y;
	for(int i=1;i<=n+n;i++)p[i]=a[i]*a[i+1],sp[i]=sp[i-1]+p[i]; // 每条边对应的叉乘，及其前缀和
	for(int i=1;i<=n+n;i++)px[i]=p[i]*(x[i]+x[i+1]),spx[i]=spx[i-1]+px[i]; // 同理
	for(int i=1;i<=n+n;i++)py[i]=p[i]*(y[i]+y[i+1]),spy[i]=spy[i-1]+py[i]; // 同理
	while(q--){
		int l,r;
		cin>>l>>r;
		if(l>r)r+=n;
		float S=(sp[r-1]-sp[l-1]+(a[r]*a[l]))/2; // 算面积
		if(S<0)S=-S;
		float cx=(spx[r-1]-spx[l-1]+(x[r]+x[l])*(a[r]*a[l]))/S/6; // 使用重心公式
		float cy=(spy[r-1]-spy[l-1]+(y[r]+y[l])*(a[r]*a[l]))/S/6;
		cout<<fixed<<setprecision(20)<<cx<<' ';
		cout<<fixed<<setprecision(20)<<cy<<'\n';
	}
	return 0;
}
```
:::

---

### 题解 5：题解：AT_abc472_f [ABC472F] Centroid of a Slice

- 作者：Sunrise_up（UID 1368983）
- 发布时间：2026-08-26 14:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wkmnnoaf

求点赞 qwq！

## 题意

平面上有一个凸 $n$ 边形 $P$，顶点按**逆时针**编号$1,2,\dots,n$，顶点 $i$ 坐标 $(x_i,y_i)$。

有 $q$ 次询问，每次给出两个不同的顶点 $u,v$，$u,v$ 在多边形边界上不相邻。

连接 $u\to v$ 的有向线段把原凸多边形切成两块，记 $P'$ 为在有向直线 $u\to v$ 右侧的那块多边形。

求 $P'$ 的几何中心。

该形心定义为，将多边形内部视为密度均匀的薄板求得的重心。

$4\le n\le 3\times 10^4$，$1\le q\le 2\times 10^5$，$|x_i|,|y_i|\le 5\times 10^5$，坐标都是整数。

## 思路

首先，我们需要在网上查一查公式。

所以，你可能需要了解**鞋带公式**和**多边形的形心**，这个可以在网上看到。

然后我们知道形心 $(C_x,C_y)$ 的计算公式为：

$$
A=\frac{1}{2}\sum_{i=0}^{n-1}(x_iy_{i+1}-x_{i+1}y_i)\\

C_x=\frac{1}{6A}\sum_{i=0}^{n-1}(x_i+x_{i+1})(x_iy_{i+1}-x_{i+1}y_i)\\

C_y=\frac{1}{6A}\sum_{i=0}^{n-1}(y_i+y_{i+1})(x_iy_{i+1}-x_{i+1}y_i)
$$


其中 $A$ 为多边形面积，其中 $x_0=x_n,y_0=y_n$。

我们需要找到构成 $P'$ 的点集，容易发现当 $u<v$ 时是 $u,u+1,\dots,v$，否则就是 $u,u+1,\dots,n,1,2,\dots,v$。

其实可以借助样例理解。

然后你会发现这些点都是原本 $n$ 个点连续的一段，于是前缀和搞定。

## 代码

时间复杂度 $O(n+q)$。

记得需要 `__int128`。

```cpp
#include<bits/stdc++.h>
#define int long long
#define i128 __int128
#define double long double
using namespace std;
const int N=30010;
int n,q,l,r,x[N],y[N],c[N],s[N];
__int128 cx[N],cy[N],sx[N],sy[N];
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++)cin>>x[i]>>y[i];
	x[n+1]=x[1],y[n+1]=y[1];
	for(int i=1;i<=n;i++){
		int c=x[i]*y[i+1]-x[i+1]*y[i];
		s[i]=s[i-1]+c,
		sx[i]=sx[i-1]+(i128)(x[i]+x[i+1])*c,
		sy[i]=sy[i-1]+(i128)(y[i]+y[i+1])*c;
	}
	cout<<fixed<<setprecision(15);
	while(q--){
		cin>>l>>r,r--;
		int c;
		i128 cx,cy;
		if(l<=r)c=s[r]-s[l-1],cx=sx[r]-sx[l-1],cy=sy[r]-sy[l-1];
		else c=s[n]-s[l-1]+s[r],cx=sx[n]-sx[l-1]+sx[r],cy=sy[n]-sy[l-1]+sy[r];
		int cv=x[r+1]*y[l]-x[l]*y[r+1];
		c+=cv,cx+=(i128)(x[r+1]+x[l])*cv,cy+=(i128)(y[r+1]+y[l])*cv;
		double d=3.0L*c;
		cout<<(double)cx/d<<' '<<(double)cy/d<<'\n';
	}
}
```

---

### 题解 6：题解：AT_abc472_f [ABC472F] Centroid of a Slice

- 作者：liangliang517（UID 1005779）
- 发布时间：2026-08-25 10:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2amv9hvk

## 思路
计算凸多边形的面积公式为 $S=\frac{1}{2}\sum_{i=1}^{n}\left ( x_iy_{i+1}-x_{i+1}y_i \right )$，其重心坐标公式为，  
$X=\frac{1}{6S}\sum_{i=1}^{n}\left ( x_i+x_{i+1} \right ) \left ( x_iy_{i+1}-x_{i+1}y_i \right )$  
$Y=\frac{1}{6S}\sum_{i=1}^{n}\left ( y_i+y_{i+1} \right ) \left ( x_iy_{i+1}-x_{i+1}y_i \right )$  
将 $S=\frac{1}{2}\sum_{i=1}^{n}\left ( x_iy_{i+1}-x_{i+1}y_i \right )$ 代入式子得，   
$X=\frac{1}{3\sum_{i=1}^{n}\left ( x_iy_{i+1}-x_{i+1}y_i \right )}\sum_{i=1}^{n}\left ( x_i+x_{i+1} \right ) \left ( x_iy_{i+1}-x_{i+1}y_i \right )$  
$Y=\frac{1}{3\sum_{i=1}^{n}\left ( x_iy_{i+1}-x_{i+1}y_i \right )}\sum_{i=1}^{n}\left ( y_i+y_{i+1} \right ) \left ( x_iy_{i+1}-x_{i+1}y_i \right )$  
其中 $n+1=1$。那么只需要求出 $\sum_{i=1}^{n}\left ( x_iy_{i+1}-x_{i+1}y_i \right )$ 和 $\sum_{i=1}^{n}\left ( x_i+x_{i+1} \right ) \left ( x_iy_{i+1}-x_{i+1}y_i \right )$ 和 $\sum_{i=1}^{n}\left ( y_i+y_{i+1} \right ) \left ( x_iy_{i+1}-x_{i+1}y_i \right )$ 即可。

对于每个询问 $u_j$ 和 $v_j$ 如果 $u_j<v_j$ 那么就要求出第 $u_j$ 个顶点和第 $v_j$ 个顶点形成的凸多边形的重心，如果 $u_j>v_j$ 那么就要求出第 $u_j$ 个顶点至第 $N$ 个顶点和第 $1$ 个顶点至第 $v_j$ 个顶点形成的凸多边形的重心。

那么就需要动态维护上面的三个值，看到 $\sum$ 就考虑用前缀和维护。如果 $u_j<v_j$ 那么就用前缀和求出 $\sum_{i=u_j}^{v_j-1}$ 的值再单独求出 $i=v_j$ 的值。如果 $u_j>v_j$ 那么就用前缀和求出 $\sum_{i=u_j}^{n-1}$ 的值和 $\sum_{i=1}^{v_j-1}$ 的值再单独求出 $i=n$ 的值和 $i=v_j$ 的值。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
struct draw{
	long long x,y;
}a[30010];
long long n,m,u,v,sum1,sum2,sum3,b[30010],c[30010],d[30010];
int main(  ){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>a[i].x>>a[i].y;
		if(i==1) continue;
		b[i]=b[i-1]+(a[i-1].x*a[i].y-a[i].x*a[i-1].y);
		c[i]=c[i-1]+(a[i-1].x+a[i].x)*(a[i-1].x*a[i].y-a[i].x*a[i-1].y);
		d[i]=d[i-1]+(a[i-1].y+a[i].y)*(a[i-1].x*a[i].y-a[i].x*a[i-1].y);
	}
	for(int i=1;i<=m;i++){
		cin>>u>>v;
		if(u<v){
			sum1=b[v]-b[u]+(a[v].x*a[u].y-a[u].x*a[v].y);
			sum2=c[v]-c[u]+(a[v].x+a[u].x)*(a[v].x*a[u].y-a[u].x*a[v].y);
			sum3=d[v]-d[u]+(a[v].y+a[u].y)*(a[v].x*a[u].y-a[u].x*a[v].y);
		}
		else{
			sum1=b[n]-b[u]+b[v]+(a[n].x*a[1].y-a[1].x*a[n].y)+(a[v].x*a[u].y-a[u].x*a[v].y);
			sum2=c[n]-c[u]+c[v]+(a[n].x+a[1].x)*(a[n].x*a[1].y-a[1].x*a[n].y)+(a[v].x+a[u].x)*(a[v].x*a[u].y-a[u].x*a[v].y);
			sum3=d[n]-d[u]+d[v]+(a[n].y+a[1].y)*(a[n].x*a[1].y-a[1].x*a[n].y)+(a[v].y+a[u].y)*(a[v].x*a[u].y-a[u].x*a[v].y);
		}
		cout<<fixed<<setprecision(7)<<sum2*1.0/sum1/3<<" "<<sum3*1.0/sum1/3<<"\n";
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc472_f

- 作者：xuziheng0905（UID 792318）
- 发布时间：2026-08-23 10:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/400mp9zk

## ABC472F Centroid of a Slice 题解

原题链接：[洛谷](https://www.luogu.com.cn/problem/AT_abc472_f)、[AtCoder](https://atcoder.jp/contests/abc472/tasks/abc472_f)

### 题意简述

在一个平面直角坐标系 $xOy$ 中，有一个凸 $N$ 边形 $P$，已知其所有顶点的坐标。

对于每个询问，需要查询 $P$ 在向量 $\overrightarrow{uv}$ 右侧的部分的几何中心坐标。

### 解题思路

::::warning[基础概念]
首先理解一下两个概念：几何中心，以及向量的右侧。

几何中心，又名形心，把多边形内部视作均匀薄薄板求得的重心就是几何中心。

其坐标计算公式如下：

对于一个 $n$ 个顶点的凸多边形，设其顶点按照逆时针顺序分别为 $v_1 \sim v_n$，其中顶点 $v_i$ 的坐标为 $(x_i,y_i)$。

记 $T_i\ (1 \le i \le n)$ 表示叉积 $x_i y_{i_1} - x_{i+1} y_i$ 的结果，有面积公式 $S = \frac{1}{2} \left| \sum\limits_{i = 1}^n T_i  \right|$。

则其几何中心的坐标为
$$
\begin{cases}
X &= \dfrac{1}{6S}\sum\limits_{i = 1}^n (x_i + x_{i+1})T_i \\
Y &= \dfrac{1}{6S}\sum\limits_{i = 1}^n (y_i + y_{i+1})T_i
\end{cases}
$$

那么，一个向量的右侧是哪边，水平向量是不是没有右侧呢？显然不是。

对于一个向量 $\overrightarrow{uv}$，它的右侧简单来讲是这样的：假设你站在 $u$ 处，沿着向量 $\overrightarrow{uv}$ 的方向向 $v$ 前进，此时你的右侧就是向量 $\overrightarrow{uv}$ 的右侧，当然左侧也同理。

依据此理，水平向左/右的向量的右侧就分别为它们的上/下方啦，所以不用考虑这个问题。
::::

::::info[快速计算]
由于要回答 $Q$ 次询问，所以每次回答必须做到 $O(1)$。

首先，由于叉积 $T_i$ 是有符号结果，所以可以对 $T_i$ 做前缀和，同理，也需要对 $(x_i + x_{i+1})T_i$ 和 $(y_i + y_{i+1})T_i$ 做前缀和。

每次计算时，由于无向边 $uv$ 也应当计入答案，所以要对它算出 $T_{u \to v}$ 与其他两个结果。
::::

::::info[特殊处理]
这一部分比较容易。

由于向量是有方向的，所以对于 $\overrightarrow{uv}$ 和 $\overrightarrow{vu}$，必然有一个是 $u > v$ 的，这意味着要在环上处理问题。

那就请出专业对口的老祖：拉长翻倍，将点集与前缀和数组复制一份接到后面就行，如果 $u > v$ 就给 $v$ 加上 $n$ 再处理。
::::

::::success[具体实现]
```cpp
#include <bits/stdc++.h>
using namespace std;
long double k,u,v,w,w1,w2,sum,s[120010],s1[120010],s2[120010];
struct node{long double x,y;}a[120010];
double _x,_y;
int n,m,x,y;
int main(){
	cin>>n>>m;
	for (int i=1;i<=n;i++){
		scanf("%lf%lf",&_x,&_y);
		a[i]=a[n+i]={_x,_y};  // 拉长翻倍
	}
	for (int i=1;i<=n;i++){  // 预处理前缀和
		k=a[i].x*a[i+1].y-a[i+1].x*a[i].y;
		s[i]=s[i-1]+k;
		s1[i]=s1[i-1]+(a[i].x+a[i+1].x)*k;
		s2[i]=s2[i-1]+(a[i].y+a[i+1].y)*k;
	}
	for (int i=1;i<=n;i++){  // 拉长翻倍 Part 2
		s[n+i]=s[i]+s[n];
		s1[n+i]=s1[i]+s1[n];
		s2[n+i]=s2[i]+s2[n];
	}
	while (m--){
		scanf("%d%d",&x,&y);
		if (x>y) y+=n; // 翻倍处理
		k=a[y].x*a[x].y-a[x].x*a[y].y;  // 现场计算 uv 的贡献
		u=(a[x].x+a[y].x)*k;
		v=(a[x].y+a[y].y)*k;
		sum=(s[y-1]-s[x-1]+k)/2;
		printf("%.12Lf %.12Lf\n",(s1[y-1]-s1[x-1]
			+u)/sum/6,(s2[y-1]-s2[x-1]+v)/sum/6);
		// 一定要用 %Lf 而不是 %lf！不然会 UB！
	}
	return 0;
}
```
::::

### 后记

其实本来能过 F 的，结果由于输出 `long double` 时使用了 `%lf` 而不是 `%Lf` 与 AC 失之交臂，最终只通过了 $5$ 题。（然后我在赛后两分钟发现了这个错误并成功通过qwq...）

---

### 题解 8：题解：AT_abc472_f [ABC472F] Centroid of a Slice

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-08-26 11:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/96pa5l7k

## 题意简述

给你一个 $n$ 个点的多边形，记第 $i$ 个点 $A_i$ 的坐标为 $(x_i, y_i)$。有 $q$ 次询问，每次给出 $u,v$，求多边形在向量 $\overrightarrow{A_uA_v}$ 右侧的部分的几何中心。

$n \le 3 \times 10^4$，$q \le 2 \times 10^5$，$|x_i|,|y_i| \le 5 \times 10^5$。

## 前置知识

多边形的几何中心坐标公式，见 [此处](https://baike.baidu.com/item/%E5%BD%A2%E5%BF%83)。


我们只需要知道，对于顶点按逆时针排列的多边形 $A_1A_2A_3 \dots A_n$，记 $A_i(x_i, y_i)$，$A_i \times A_j = x_iy_j - y_ix_j$（即 $\triangle OA_iA_j$ 的有向面积），令 $A_{n+1} = A_1$，则其面积 $S$ 满足：

$$
S = \frac{1}{2} \sum_{i=1}^n A_i \times A_{i+1}
$$

其几何中心 $C$ 满足：

$$
x_C = \frac{1}{6S} \sum_{i=1}^n (A_i \times A_{i+1})(x_i + x_{i+1}) \\ y_C = \frac{1}{6S} \sum_{i=1}^n (A_i \times A_{i+1})(y_i + y_{i+1})
$$

## 思路

考虑断环成链，令 $A_{i + n} = A_i(1 \le i \le n)$，若 $v < u$ 则令 $v \gets v + n$。划分出的半个多边形即 $A_uA_{u+1}A_{u+2}\dots A_v$。

带入上述公式，可得：

$$
S' = A_v \times A_u + \sum_{i=u}^{v-1} A_i \times A_{i+1} \\ x_{C'} = \frac{1}{6S'} ((A_v \times A_u)(x_u + x_v) + \sum_{i=u}^{v-1} (A_i \times A_{i+1})(x_i + x_{i+1})) \\ y_{C'} = \frac{1}{6S'} ((A_v \times A_u)(y_u + y_v) + \sum_{i=u}^{v-1} (A_i \times A_{i+1})(y_i + y_{i+1}))
$$

我们发现，每个式子的第一项都可以 $O(1)$ 计算，而后面的部分预处理前缀和可以做到 $O(n)$ 预处理 $O(1)$ 查询。

时间复杂度 $O(n + q)$。

## 代码

注意需要使用 `long double`。~~如果你用整数存储前缀和就当我没说。~~

```cpp
#include <bits/stdc++.h>
using namespace std;
using ld = long double;
int n, q;
struct Point {
  ld x, y;
  Point(ld _x = 0, ld _y = 0) : x(_x), y(_y) {}
} a[30007];
ld cross(const Point &b, const Point &c) { return b.x * c.y - b.y * c.x; }
ld pc[30007]; // 叉积前缀和
ld px[30007]; // x 坐标分子前缀和
ld py[30007]; // y 坐标分子前缀和
int u, v;
ld s, tx, ty;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> q;
  for (int i = 1; i <= n; i++)
    cin >> a[i].x >> a[i].y;
  for (int i = 1; i <= n; i++) {
    pc[i] = pc[i - 1] + cross(a[i], a[i % n + 1]);
    px[i] = px[i - 1] + cross(a[i], a[i % n + 1]) * (a[i].x + a[i % n + 1].x);
    py[i] = py[i - 1] + cross(a[i], a[i % n + 1]) * (a[i].y + a[i % n + 1].y);
  }
  cout << fixed << setprecision(15);
  while (q--) {
    cin >> u >> v;
    s = (pc[v - 1] - pc[u - 1] + (u > v ? pc[n] : 0) + cross(a[v], a[u])) / 2; // 没必要显式断环成链，加上第 n 项效果相同
    tx = px[v - 1] - px[u - 1] + (u > v ? px[n] : 0) +
         cross(a[v], a[u]) * (a[u].x + a[v].x);
    ty = py[v - 1] - py[u - 1] + (u > v ? py[n] : 0) +
         cross(a[v], a[u]) * (a[u].y + a[v].y);
    cout << tx / (6 * s) << ' ' << ty / (6 * s) << '\n';
  }
}
```

---

### 题解 9：题解：AT_abc472_f [ABC472F] Centroid of a Slice

- 作者：kkksc_000（UID 1757818）
- 发布时间：2026-08-28 13:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vul9eggk

# 题目

在 $xy$ 平面上存在一个凸 $N$ 边形 $P$。多边形 $P$ 的顶点按照**逆时针方向**编号为 $1,2,\dots,N$，第 $i$ 个顶点的坐标为 $(x_i,y_i)$。

请处理 $Q$ 次询问。
第 $j$ 次询问给出两个不同的顶点 $u_j$ 和 $v_j$。保证 $u_j$ 和 $v_j$ 在多边形的边界上**不相邻**。

连接顶点 $u_j$ 与 $v_j$ 的线段把 $P$ 分割成两个多边形。记 $P'$ 为：沿着**从 $u_j$ 指向 $v_j$ 的有向直线，位于直线右侧**的那个子多边形。
求出 $P'$ 的几何中心坐标（形心：将多边形内部看作一块密度均匀的薄平板所求得的形心）。
## 概念解释
1. **convex N‑gon 凸N边形**
所有顶点向外凸出，对角线全部落在多边形内部。输入顶点是逆时针顺序。

2. **directed line from $u_j$ to $v_j$ 有向直线**
想象你站在点 $u_j$，面朝点 $v_j$，你的右手边就是题目说的「右侧」，可以用叉积判断。

3. **centroid 薄平板形心**
⚠️ **不是各个顶点坐标求平均！是面积加权形心。**

设多边形顶点 $(x_1,y_1),(x_2,y_2),\dots,(x_n,y_n)$，规定 $x_{n+1}=x_1,\ y_{n+1}=y_1$。

$
\begin{aligned}
2A &= \left|\sum_{i=1}^{n}\big(x_i y_{i+1}-x_{i+1}y_i\big)\right| \\[4pt]
C_x &= \frac{1}{6A}\sum_{i=1}^{n} \big(x_i+x_{i+1}\big)\big(x_i y_{i+1}-x_{i+1}y_i\big) \\[4pt]
C_y &= \frac{1}{6A}\sum_{i=1}^{n} \big(y_i+y_{i+1}\big)\big(x_i y_{i+1}-x_{i+1}y_i\big)
\end{aligned}
$

- $A$：多边形面积
- $(C_x,C_y)$：均匀薄平板的形心坐标

## 解题思路
1. 凸多边形被对角线 $u\to v$ 切成两块，我们需要取有向线段右侧那一块。
2. 把多边形复制一遍做环形，预处理三项前缀和：
   - 叉积前缀和（求有向面积）
   - $cx$ 累加项前缀和
   - $cy$ 累加项前缀和
3. 每次询问，快速取出子多边形的连续顶点段，再补上对角线回边，代入公式算出面积与形心。
4. 输出，保留足够精度。

思路有了，宝子们自己可以写吧

由AI辅助完成

---

