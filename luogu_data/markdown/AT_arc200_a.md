# AT_arc200_a [ARC200A] Dot Product

- 难度：提高+/省选−（difficulty=4）
- 标签：构造
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc200_a

## 题目描述

给定长度为 $ N $ 的正整数序列 $ A=(A_1,A_2,\ldots,A_N) $ 和 $ B=(B_1,B_2,\ldots,B_N) $。

判断是否存在满足以下所有条件的整数序列 $ X=(X_1,X_2,\ldots,X_N) $，如果存在，请输出一个满足条件的序列。

- $ -10^8\le\ X_i\le\ 10^8 $ $ (1\le\ i\le\ N) $
- $ \displaystyle\ \sum_{i=1}^N\ A_iX_i\ >\ 0 $
- $ \displaystyle\ \sum_{i=1}^N\ B_iX_i\ <\ 0 $

给定 $ T $ 个测试用例，请对每个用例输出答案。

## 输入格式

输入通过标准输入给出，格式如下：

> $ T $  
> $ \text{case}_1 $  
> $ \text{case}_2 $  
> $ \vdots $  
> $ \text{case}_T $  

每个测试用例的格式如下：

> $ N $  
> $ A_1 $ $ A_2 $ $ \ldots $ $ A_N $  
> $ B_1 $ $ B_2 $ $ \ldots $ $ B_N $

## 输出格式

对每个测试用例，按顺序输出答案，每个答案占一行。

对于每个测试用例，如果不存在满足所有条件的 $ X $，则输出 `No`。

如果存在，输出满足条件的 $ X $，格式如下：

> Yes  
> $ X_1 $ $ X_2 $ $ \ldots $ $ X_N $  

如果有多个满足条件的 $ X $，输出任意一个均可。

## 样例

### 样例输入 #1

```text
3
3
3 1 4
1 5 1
3
4 4 4
7 7 7
4
20 25 6 15
31 41 59 26
```

### 样例输出 #1

```text
Yes
4 -5 1
No
Yes
45 -10 -40 11
```

## 提示

### 约束条件

- $ 1\le\ T\le\ 2\times\ 10^5 $。
- $ 1\le\ N\le\ 2\times\ 10^5 $。
- $ 1\le\ A_i,B_i\le\ 10^5 $。
- 所有测试用例的 $ N $ 的总和不超过 $ 2\times\ 10^5 $。
- 输入的所有值均为整数。

### 样例解释 #1

对于第一个测试用例，$ X=(4,-5,1) $ 满足：
- $ \displaystyle\ \sum_{i=1}^3\ A_iX_i=3\times\ 4+1\times\ (-5)+4\times\ 1=11\ >\ 0 $
- $ \displaystyle\ \sum_{i=1}^3\ B_iX_i=1\times\ 4+5\times\ (-5)+1\times\ 1=-20\ <\ 0 $

因此满足条件。其他满足条件的 $ X $ 还包括 $ (3,-3,1) $ 或 $ (27,-40,22) $ 等。

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_arc200_a 点积

- 作者：zengziqvan（UID 935908）
- 发布时间：2025-06-21 18:29
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/617ya9di

## 前言

感谢此题使我逃离了 rating 掉 40+ 的噩梦！~~尽管最后还是掉分了。~~

## 题解

我们不妨先考虑 $n=2$ 时的情况。

设序列中取出两对数为：

$$
A_i,A_j\\
B_i,B_j
$$

假设 $A_i,B_i$ 的系数是 $-x$，$A_j,B_j$ 的系数为 $y$。

显然 $x,y>0$（系数必定一正一负）

对于 $A$：

$$
y\times A_j-x\times A_i>0\\
\frac{A_j}{A_i}>\frac{x}{y}
$$

对于 $B$：

$$
y\times B_j-x\times B_i<0\\
\frac{B_j}{B_i}<\frac{x}{y}
$$

即：

$$
\frac{B_j}{B_i}<\frac{x}{y}<\frac{A_j}{A_i}
$$

**引理**

$$
a,b,c,d>0,\frac{a}{b}<\frac{c}{d}\Rightarrow \frac{a}{b}<\frac{a+c}{b+d}<\frac{c}{d}
$$

>证明：
>
>证左半部分，右半部分同理。
>$$
>\begin{aligned}
>&\frac{a}{b}<\frac{c}{d}\\
>\Rightarrow &ad-bc<0\\
>\Rightarrow &ab+ad-ab-bc<0\\
>\Rightarrow &a(b+d)-b(a+c)<0\\
>\Rightarrow &\frac{a(b+d)-b(a+c)}{b(b+d)}<0\\
>\Rightarrow &\frac{a}{b}-\frac{a+c}{b+d}<0\\
>\Rightarrow &\frac{a}{b}<\frac{a+c}{b+d}
>\end{aligned}

回到不等式：

$$
\frac{B_j}{B_i}<\frac{x}{y}<\frac{A_j}{A_i}
$$

根据引理，显然可以令 $x\gets A_j+B_j,y\gets A_i+B_i$。

又有 $A_i,B_i\le 10^5$，故上述构造一定可以满足系数范围。

接着考虑 $n>2$ 时的情况：

注意到我们只需要找到一对满足 $
\frac{B_j}{B_i}<\frac{A_j}{A_i}
$ 的 $i,j$ 单独构造，其他系数均为 $0$ 即可。

直接做有点麻烦，考虑化式子。

$$
\frac{B_j}{B_i}<\frac{A_j}{A_i} \Rightarrow \frac{A_i}{B_i}<\frac{A_j}{B_j}
$$

故如果所有 $\frac{A_i}{B_i}=\frac{A_j}{B_j}$ 则无解。

否则找到一对 $i,j$ 满足 $\frac{A_i}{B_i}<\frac{A_j}{B_j}$ 按上述方法构造即可。

[代码](https://atcoder.jp/contests/arc200/submissions/66807730)

---

### 题解 2：题解：AT_arc200_a [ARC200A] Dot Product

- 作者：Galois_Field_1048576（UID 360265）
- 发布时间：2025-06-24 11:24
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/aefciolr

这篇题解的篇幅本不应该这么长。写这篇题解是为了提供一些解法上的直觉。

我们说明：本文中粗斜体（`\boldsymbol`）字体表示向量。下面使用尖括号表示内积：
$$
\langle -, - \rangle.
$$

本题的题意要求构造一个各维度充分小的向量 $\boldsymbol x$，使得它与给定向量 $\boldsymbol \alpha, \boldsymbol \beta$ 满足条件：
$$
\langle \boldsymbol x, \boldsymbol \alpha \rangle > 0, \langle \boldsymbol x, \boldsymbol \beta \rangle < 0.
$$
为了方便图示，我们考虑 $n = 2$ 情形。

当 $n = 2$ 时，根据
$$
\langle \boldsymbol v, \boldsymbol w \rangle = |v| \cdot |w| \cdot \cos \theta,
$$
有 $\langle \boldsymbol x, \boldsymbol \alpha \rangle > 0$ 当且仅当二者夹角为锐角。同理，$\langle \boldsymbol x, \boldsymbol \alpha \rangle < 0$ 当且仅当二者夹角为钝角。如图是将这两个区域求交的结果：
![](https://cdn.luogu.com.cn/upload/image_hosting/rasxrc6v.png)
（图中 $\boldsymbol \alpha = \overrightarrow{OB}, \boldsymbol \beta = \overrightarrow{OC}$）我们在橙色区域取一个向量 $\boldsymbol x$，则相当于使得其斜率在 $g_1, f_1$ 两条直线之间。对于它们的斜率，是很容易计算的，当 $\boldsymbol \alpha = \begin{pmatrix} x_1 \\ y_1 \end{pmatrix}, \boldsymbol \beta = \begin{pmatrix} x_2 \\ y_2 \end{pmatrix}$ 时：
$$
g_1 : y = \dfrac {-x_2}{y_2} \cdot x, f_1 : y = \dfrac{-x_1}{y_1} \cdot x.
$$
（证明是初中常见结论：$\ell \perp \ell' \iff k_\ell \cdot k_{\ell'} = -1$。）

于是我们只需要取到一个值 $\dfrac pq$ 在两个斜率之间即可。一个常规的取法是**分数中项**（mediant），其定义为：
$$
\dfrac ab \oplus \dfrac cd = \dfrac{a+c}{b+d}.
$$
这样的 $\dfrac pq$ 显然会使得 $p, q$ 很小。

对于 $n > 2$ 的情况，取两维使得这两维的构成的二维向量向量不共线，其余维度取 $0$ 即可。

---

### 题解 3：ARC200A 点积

- 作者：Tairitempest（UID 785784）
- 发布时间：2025-06-19 21:09
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5b0vmpbv

## [ARC200A]
如果所有的 $a_i$ 和 $b_i$ 的比值全部相同，显然是不可以的，因为任意一个比值都是正的，而总和的比值一定是不变的，即为这个相同的值。

如果存在两个不同的比值：$\frac{a_1}{b_1}$ 和 $\frac{a_2}{b_2}$，且$\frac{a_1}{b_1}>\frac{a_2}{b_2}$，那么就可以推出 $a_1b_2-a_2b_1>0$，即 $a_2b_1-a_1b_2<0$。

考虑如何让相同下标字母的系数相同，通过对照两个等式，可以发现我们可以充分发扬人类智慧，给上面两个式子补上对应的系数项，此时可以发现补上的两项抵消了！即可以推出 $a_1(a_2+b_2)-a_2(a_1+b_1)>0$，$(a_2+b_2)b_1-(a_1+b_1)b_2<0$。我们只需令 $x_1=a_2+b_2,x_2=-(a_1+b_1)$ 即可。

得出结论后，构造和判断是朴素的。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll t,n,x[200010];
struct P{
	ll a,b,id;
} p[200010];

bool comp(P A,P B){
	return A.a*B.b>B.a*A.b;
}

int main(){
	cin>>t;
	while(t--){
		cin>>n;
		for(int i=1;i<=n;i++) cin>>p[i].a;
		for(int i=1;i<=n;i++) cin>>p[i].b;
		for(int i=1;i<=n;i++) p[i].id=i;
		for(int i=1;i<=n;i++) x[i]=0;
		sort(p+1,p+n+1,comp);
		if(p[1].b*p[n].a==p[1].a*p[n].b){
			cout<<"No"<<endl;
			continue;
		}
		cout<<"Yes"<<endl;
		x[p[1].id]=p[n].a+p[n].b;
		x[p[n].id]=-p[1].a-p[1].b;
		for(int i=1;i<=n;i++) cout<<x[i]<<" ";
		cout<<endl;
	}
	return 0;
}
```

---

### 题解 4：题解：AT_arc200_a [ARC200A] Dot Product

- 作者：WorldMachine（UID 879904）
- 发布时间：2025-06-19 09:00
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/hb3ay5g4

如果所有 $\dfrac{A_i}{B_i}$ 均相等，则不存在一种 $X$ 符合条件。

发现 $X$ 只要有两个位置非 $0$ 即可，找到 $\dfrac{A_i}{B_i}$ 最小和最大的位置，设其为 $i,j$，那么有：
$$
\left\{
\begin{aligned}
&A_iX_i+A_jX_j>0\\
&B_iX_i+B_jX_j<0
\end{aligned}
\right.
$$
想到使 $A_iX_i+A_jX_j=-B_iX_i-B_jX_j$，即 $(A_i+B_i)X_i=-(A_j+B_j)X_j$，令 $X_i=-A_j-B_j,X_j=A_i+B_i$ 即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N = 2e5 + 5;
int T, n, a[N], b[N], c[N];
signed main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> T;
	while (T--) {
		cin >> n;
		for (int i = 1; i <= n; i++) cin >> a[i];
		for (int i = 1; i <= n; i++) cin >> b[i];
		int mn = 1, mx = 1;
		for (int i = 2; i <= n; i++) {
			if (a[i] * b[mn] < a[mn] * b[i]) mn = i;
			if (a[i] * b[mx] > a[mx] * b[i]) mx = i;
		}
		if (mn == mx) { cout << "No\n"; continue; }
		for (int i = 1; i <= n; i++) c[i] = 0;
		c[mx] = a[mn] + b[mn], c[mn] = -a[mx] - b[mx];
		cout << "Yes\n";
		for (int i = 1; i <= n; i++) cout << c[i] << ' ';
		cout << '\n';
	}
}
```

---

### 题解 5：题解：AT_arc200_a [ARC200A] Dot Product

- 作者：wjyppm1403（UID 578829）
- 发布时间：2025-10-20 21:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vhlo8rth

考虑为什么给的是 $a_{i},b_{i}\ge 1$ 而非任意整数。手摸几个样例发现难点在于让 $\sum\limits b<0$。考虑调整法入手，首先给出一组全为 $0$ 的解，任意让一个组为 $1$。那么有解当且仅当存在另一组满足 $a_i$ 和 $b_{i}$，$a_{j}$ 与 $b_{j}$ 在调整两者对应的 $x$ 的时候，对应结果不能成比例。说人话就是 $\dfrac{a_{i}}{b_{i}}\neq \dfrac{a_{j}}{b_{j}}$。

即无解的充要条件：即所有 $\dfrac{a_{i}}{b_{i}}$ 相同。考虑证明：假设 $a_{i}=kb_{i}$, $a_{i}$ 和 $b_{i}$ 之间是线性比例。由此，我们可以得出 $\sum\limits_{i} a_{i}x_{i}=k\sum\limits_{i}b_{i}x_{i}$ 的结论，进一步推断出无解。

无解的判断是容易的，但是怎么瞪出来一组解就很拼运气了，我没有那么多的运气我要攒攒 RP。那么考虑如何正向思考构造出一组解，源命题即要求：

$$\begin{cases}
a_{1}x_{i}+a_{2}x_{j}>0 \\
b_{1}x_{i}+b_{2}x_{j}<0
\end{cases}
$$
构造出一组解 $(x_i,x_{j})$。注意到这玩意是线性方程，考虑用线代表示：

$$\begin{pmatrix}
 a_1 & a_2 \\
 b_1 & b_2
\end{pmatrix}\begin{pmatrix}
x_{i}\\ x_j
\end{pmatrix}=\begin{pmatrix}
\alpha  \\ -\beta
\end{pmatrix}$$
注意到，由于系数矩阵满足 $\dfrac{a_1}{b_{1}}\neq \dfrac{a_2}{b_2}$，行列式不为零，方程有唯一解。对于求解，考虑克莱姆法则，设 $D$ 为系数矩阵的行列式运算结果，有 $D=a_{1}b_{2}-a_{2}b_{1}$。那么有：

$$x_{i}=\dfrac{\alpha b_{2}+\beta a_{2}}{D},x_{j}=\dfrac{-\alpha b_{1}-\beta a_{1}}{D}$$
只要 $\alpha>0$ 和 $\beta>0$ 即可满足不等式条件。问题在于如何构造整数解，不妨令 $\alpha=\beta=|D|$。那么有：

$$x_{i}=\dfrac{\alpha b_{2}+\beta a_{2}}{D}=\dfrac{|D|(a_{2}+b_{2})}{D}=\text{sgn}(D)(a_{2}+b_{2})$$
$$x_{j}=\dfrac{-\alpha b_{1}-\beta a_{1}}{D}=\dfrac{-|D|(a_{1}+b_{1})}{D}=-\text{sgn}(D)(a_{1}+b_{1})$$
其中 $\text{sgn}(D)$ 表示 $D$ 的符号，即 $D<0$ 的时候 $\text{sgn(D)}=-1$，反之 $>0$ 为 $1$。容易验证代回后自然成立，问题在于挑出两组 $(a,b)$ 满足 $\dfrac{a_{i}}{b_{i}}\neq \dfrac{a_{j}}{b_{j}}$。随便找一个最小和最大的即可，时间复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int MN=5e5+15,INF=1e9;
int n,a[MN],b[MN],mn,mx,res[MN];

void init(){
    for(int i=1;i<=n;i++){
        res[i]=0;
    }
    mn=mx=1;
}

void solve(){
    cin>>n;
    init();
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    for(int i=1;i<=n;i++){
        cin>>b[i];
    }
    for(int i=1;i<=n;i++){
        if(a[mn]*b[i]>a[i]*b[mn]){
            mn=i;
        }
        if(a[mx]*b[i]<a[i]*b[mx]){
            mx=i;
        }
    }
    if(mn==mx){
        cout<<"No\n";
        return;
    }
    cout<<"Yes\n";
    res[mx]=(a[mn]+b[mn]);
    res[mn]=-(a[mx]+b[mx]);
    for(int i=1;i<=n;i++){
        cout<<res[i]<<' ';
    }
    cout<<'\n';
}

signed main(){
    int T;
    cin>>T;
    while(T--){
        solve();
    }

    return 0;
}
```

---

### 题解 6：AT arc200 A - Dot Product 题解

- 作者：Rosabel（UID 1367429）
- 发布时间：2025-06-18 15:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/w4rjtetu

我并不知道这题是怎么想到的，因为这道题我也是问别人才会的。

当所有 $\frac{a}{b}$ 全部相同时无解，因为此时显然 $\sum a$ 和 $\sum b$ 的比例固定，同为 0 或者同正同负。

剩余的情况就是存在一组 $(i,j)$，使得 $\frac{a_i}{b_i}\lt\frac{a_j}{b_j}$。尝试去构造出合法的 $x_i,x_j$ 使得 $a_ix_i+a_jx_j\gt0,b_ix_i+b_jx_j\lt0$ 成立。其他的 $x$ 全取 $0$ 也是合法的。发现我们唯一能够利用的条件是上面分式不等式转化后的 $a_ib_j\lt a_jb_i$。那么猜想存在一组与 $a_i,a_j,b_i,b_j$ 有关的解使上述不等式组成立。@[naroanah](https://www.luogu.com.cn/user/232516) 提供了如下解：
$$
x_i=-(a_j+b_j),x_j=a_i+b_i
$$
最后得到的结果是 $a_jb_i-a_ib_j\gt0$，$a_ib_j-a_jb_i\lt0$。满足条件。

代码不放了，讲解够显然了。

---

### 题解 7：ARC200A

- 作者：zhangbo1000（UID 760291）
- 发布时间：2025-06-16 13:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ajrczyf0

代码五分钟，思路半小时。

首先如果有 $i$ 使 $A_i,B_i$ 异号，显然这个位置填 $1$ 或 $-1$，其它全填 $0$ 就行。

然后考虑所有 $A_i,B_i$ 分别同号的情况，显然我们至少需要在两个位置的 $X_i$ 放非零的数。

~~然后因为这道题是 A 猜测不会很难，所以~~尝试只用两个位置的 $X_i$ 非零来构造答案。

不妨设这两个位置为 $i,j$，考虑能否构造使 $A_iX_i+A_jX_j>0,B_iX_i+B_jX_j<0$，这是个很弱的限制，却涉及了一堆变量，这不利于我们的分析，于是考虑能否构造 $A_iX_i+A_jX_j=-(B_iX_i+B_jX_j)$，且不等于 $0$。

移项得 $X_i(A_i+B_i)=-X_j(A_j+B_j)$，容易发现 $X_i=A_i+B_i,X_j=-(A_i+B_i)$ 是一组可行解。

再考虑上式不等于零，化简易得 $A_iB_j\ne A_jB_i$，这又等价于 $\frac{A_i}{B_i}\ne \frac{A_j}{B_j}$，所以我们只需要判断是否所有的 $\frac{A_i}{B_i}$ 都相等，如果有不相等的再找一组构造答案即可。

当然此时可能有 $A_iX_i+A_jX_j<0,B_iX_i+B_jX_j>0$，只需要给 $X_i,X_j$ 取反即可。

再考虑所有的 $\frac{A_i}{B_i}$ 都相等的情况，观察样例猜测无解，事实也是如此，因为，设 $x=\frac{A_i}{B_i}$，有：

$$\sum_{i=1}^N A_iX_i =x\sum_{i=1}^N B_iX_i$$

我们在讨论 $A_i,B_i$ 同号的情况，所以 $x$ 大于 $0$，所以 $\sum_{i=1}^N A_iX_i$ 和 $\sum_{i=1}^N B_iX_i$，同号，不会一正一负，故无解。

[代码和评测记录。](https://atcoder.jp/contests/arc200/submissions/66823132)

---

### 题解 8：题解：AT_arc200_a [ARC200A] Dot Product

- 作者：WaterM（UID 943083）
- 发布时间：2026-01-01 23:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pq454v3p

题目名称提示一手。样例的无解情况再提示一手。

根据题目名称。我们想到向量的点乘。  
然后这个点乘的正负让我们想到了夹角是锐角，或钝角。

然后两个向量共线一定无解了。

接下来，发现只去不共线的某两维就能构造出来。  
只考虑 $n=2$ 的情况。
- 给定的 $A,B$ 夹角为锐角：我们根据糖水不等式（若 $\frac ab < \frac cd$，则 $\frac ab < \frac {a+c}{b+d}<\frac bd$，其中 $a,b,c,d>0$）不难取出一个夹在 $A,B$ 之间的向量。旋转 $\frac \pi 4$ 即可。
- 否则，取夹在 $A$ 和 $-B$ 即可。

---

