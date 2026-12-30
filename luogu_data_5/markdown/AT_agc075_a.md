# AT_agc075_a [AGC075A] Divide Grid

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc075_a

## 题目描述

有一个 $N \times N$ 的网格。位于从上到下第 $i$ 行、从左到右第 $j$ 列的格子称为 $(i, j)$。

对于每一种在每个格子中写 $0$ 或 $1$ 的方式，定义 $f(X)$ 如下：

- 从写有 $X$ 的一个格子出发，通过“移动到右侧相邻格子或向下相邻格子”这一操作（可以重复操作，且至少操作一次）到达另一个同样写有 $X$ 的格子的可行方案数。

请构造一种填写方式，使得 $f(0) = f(1)$。在本题限制条件下，保证一定存在解。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$

## 输出格式

输出 $N$ 行。第 $i$ 行（$1 \le i \le N$）依次输出 $(i,1),(i,2),\dots,(i,N)$ 对应格子中填写的数字，不带空格。

## 样例

### 样例输入 #1

```text
2
```

### 样例输出 #1

```text
01
01
```

### 样例输入 #2

```text
6
```

### 样例输出 #2

```text
100111
101000
100010
011101
010000
110001
```

## 提示

### 样例解释 1

对于 $f(0)$，只存在以下一种方案满足条件，因此 $f(0) = 1$：

- 从 $(1,1)$ 开始移动到 $(2,1)$。

对于 $f(1)$，只存在以下一种方案满足条件，因此 $f(1) = 1$：

- 从 $(1,2)$ 开始移动到 $(2,2)$。

由于 $f(0) = f(1)$，所以满足要求。

### 数据范围

- $1 \le N \le 500$

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_agc075_a [AGC075A] Divide Grid

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-12-26 01:46
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/ns2py7c9

首先偶数情况是一眼的，矩阵对半分互不干涉相互独立，形状又一样，于是答案一定一样。

---

思考奇数时的构造。

从小往大的开始思考，$n=1$ 不用考虑，所以先试着构造 $n=3$ 的答案。

为了检验构造，不妨先写个拍子。

---

经过大脑旋转，得到了两个 $n=3$ 的构造：

```
010
111
010
```

```
110
110
000
```

第一个没什么想法，不知道怎么扩展。

第二个好像能做？

考虑变成 $n=5$ 的样子。

```
11100
11100
11100
00000
00000
```

不行，$\texttt0$ 太多了。加点 $\texttt1$ 进去。

正确答案应该得保证 $\texttt1$ 和 $\texttt0$ 的数量差不超过 $1$ 才对吧。

```
11111
11100
11100
10000
10000
```

经过尝试……这个是对的诶。

观察这两个图形，扔掉右上到左下的对角线，是对称的。

所以这个部分答案也是相同的。

对角线的话，显然填的越中间贡献越大，所以对面要把中心点两边抢走，而我又要抢走新的的两边。

循环往下扩展，于是就变成了交替填数。

诶？那这个会不会是正解呢？

交上去，是对的。

```cpp
#include<bits/stdc++.h>
#define mod 998244353
#define int long long
using namespace std;
int qpow(int a,int b=mod-2){
    int ans=1;
    while(b){
        if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return ans;
}
int a[15][15];
int jc[25],inv[25];
int C(int n,int m){
    return jc[n]/jc[m]/jc[n-m];
}
void check(){
    int n;
    cin>>n;
    jc[0]=1;
    for(int i=1;i<=2*n;i++)jc[i]=jc[i-1]*i;
    int ans[2]={};
    for(int i=1;i<=n;i++)
    for(int j=1;j<=n;j++){
        cin>>a[i][j];
        for(int x=1;x<=i;x++)
        for(int y=1;y<=j;y++){
            if(x==i&&y==j)break;
            if(a[x][y]==a[i][j]){
                ans[a[x][y]]+=C(i-x+j-y,i-x);
                ans[a[x][y]]%=mod;
            }
        }
    }
    if(ans[0]==ans[1])cout<<"YES";
    else cout<<"NO\n"<<ans[0]<<' '<<ans[1];
}
int ans[505][505];
void slove(int n){
    for(int i=1;i<=n/2;i++)
    for(int j=1;j<=n;j++)
    ans[i][j]=1;
    for(int i=1;i<=n;i++,cout<<'\n')
    for(int j=1;j<=n;j++)
    cout<<ans[i][j];
}
void solve(){
    int n;
    cin>>n;
    if((n&1)==0){
        slove(n);
        return;
    }
    for(int i=1;i<=n;i++)
    for(int j=1;i+j<=n;j++)
    ans[i][j]=1;
    for(int i=1;i<=n;i+=2)
    ans[i][n+1-i]=1;
    for(int i=1;i<=n;i++,cout<<'\n')
    for(int j=1;j<=n;j++)
    cout<<ans[i][j];
}
signed main(){
    int t=1;
    // cin>>t;
    while(t--){
        solve();
        // check();
    }
    return 0;
}
```

还不能完结撒花。

为什么这是对的？

首先题目中做的问题其实可以用组合数来统计。

然后根据杨辉三角，偶数行奇数位和偶数位贡献来源恰好相等。

于是根据这个下面这个式子就能成立。

$$\sum_{i=2k}C_n^i=\sum_{i=2k+1}C_n^i$$

然后你会发现以对应点为问题的其中一个点，把对称轴上的点全代进去算一遍得到的结果就是这样，于是是相等的。

那么就是对的了。

---

:::info[写在最后的游记状物]

22:00 的时候决定来 agc 看看题，结果发现是好玩的构造于是就来做了。

瞪了 1min 后教导主任突然打电话过来说马上来家访，进行了准备（把房间里的所有凌乱的东西全扔到床底下）之后又被拉出去谈话，惨遭硬控 40min，最后于 23:01 想出本题做法。

之后熬夜速速写完这题结果输出格式写了空格挂两发，额外附赠被 CF 盾硬控 40min。

心态碎掉了 /ll

:::

---

### 题解 2：[AGC075A] Divide Grid 题解

- 作者：yyrwlj（UID 965685）
- 发布时间：2025-12-22 20:42
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/updbo5mg

先说一下赛时思路。

如果 $n$ 是偶数就很简单了，直接左右或者上下分成两半即可。

首先关于那个函数的计算会很复杂，所以考虑打表。

然后可以发现我们只能把 $n=3$ 的表全部打出来，因为可能的状态数是 $2^{n^2}$。

猜测奇数情况就是偶数情况的两半中间添加一些东西，再结合 $n=3$ 的表，看看都哪些符合两半加一条分割线。

其中有左上角和右下角的两半加对角线，然后我们想知道这个对角线需要长成什么样。

注意到对角线只有 $n$ 个位置，总的状态数就是 $2^n$，可以打一些 $n$ 比较大的表。

然后以 $n=5$ 和 $n=7$ 的表举例：

![](https://cdn.luogu.com.cn/upload/image_hosting/hapm5mea.png)

规律已经很明显了，将对角线上的位置按照横坐标的奇偶分组，一组填 $0$，一组填 $1$ 就做完了。

```cpp
#include <iostream>
#include <cmath>
#include <bitset>
#include <vector>
#include <queue>
#include <stack>
#include <set>
#include <map>
#include <unordered_set>
#include <unordered_map>
#include <algorithm>
#include <cstring>
#include <random>
#include <string>
#include <cstdlib>
#define lowbit(o) o & -o
#define pb push_back
#define x first
#define y second
using namespace std;
typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;
const int N = 505;
const int mod = 1e9 + 7;
const int inf = 0x3f3f3f3f;
const LL INF = 2e18;
int n,b[N][N];
void work()
{
	cin >> n;
	if (n%2==0)
	{
		for (int i=0;i<n;i++)
		{
			for (int j=0;j<n/2;j++)
				cout<<0;
			for (int j=0;j<n/2;j++)
				cout<<1;
			cout<<'\n';
		}
		return;
	}
	for (int i=0;i<n-1;i++)
		for (int j=0;j<=n-i-2;j++)
			b[i][j]=1;
	for (int i=0;i<n;i+=2)
	{
		int x = n - i - 1, y = i;
  	b[x][y] = 1;
	}
	for (int i=0;i<n;i++)
	{
		for (int j=0;j<n;j++)
			cout<<b[i][j];
		cout<<'\n';
	}
}
signed main()
{
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    int _T = 1;
    //cin >> _T;
    while (_T--)
    	work();
    return 0;
}
```

---

### 题解 3：AGC075A 解题记录

- 作者：lkrqwq（UID 764666）
- 发布时间：2025-12-21 22:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/cuuzdp9r

这个题也太牛了！

把 $f(0) = f(1)$ 转换为 $g = f(1) - f(0) = 0$ 再下手。

考虑对于一条 $x \to y$ 的路径，如何获取它对 $g$ 的贡献的符号呢？做一个小转化，设一个只有 $1$ 和 $-1$ 的矩阵 $a$，$a_{i, j}$ 为 $-1$ 时构造 $0$，否则构造 $1$。对于 $x, y$，能产生贡献当且仅当 $a_x = a_y$，并且 $a_x = a_y = 1$ 的时候贡献符号为正，反之为负。动用观察力得 $\displaystyle\frac{a_x + a_y}{2}$。

把 $a_x$ 和 $a_y$ 拆开，设 $F(i, j)$ 为以 $(i, j)$ 为起点或终点的路径条数总和，可得：

$$
g = \frac{1}{2}\sum_{i = 0} ^ {n - 1} \sum_{j = 0} ^ {n - 1} a_{i, j} F(i, j).
$$

怎么求出 $F(i, j)$ 呢？首先对于作为终点的部分，我们枚举它的起点向下和向右需要走的步数 $(u, v)$，那么走法有 $\binom{u + v}{u}$ 种。作为起点的统计和上面同理，别忘了要去除 $u = v = 0$ 的情况。那么可得：

$$
F(i, j) = \sum_{u = 0} ^ i \sum_{v = 0} ^ j \binom{u + v}{u} + \sum_{u = 0} ^ {n - i - 1} \sum_{v = 0} ^ {n - j - 1} \binom{u + v}{u} - 2.
$$

利用朱世杰恒等式进行变换：

$$
\begin{aligned}
\sum_{u = 0} ^ i \sum_{v = 0} ^ j \binom{u + v}{u} &= \sum_{u = 0} ^ i \binom{u + j + 1}{u + 1} \\
&= \sum_{u' = 1} ^ {i + 1} \binom{u' + j}{u'}
\\
&= \sum_{u' = 0} ^ {i + 1} \binom{u' + j}{u'} - 1 \\
&= \binom{i + j + 2}{i + 1} - 1.
\end{aligned} 
$$

代入原式，得：

$$
\begin{aligned}
F(i, j) &= \binom{i + j + 2}{i + 1} - 1 + \binom{(n - i - 1) + (n - j - 1) + 2}{(n - i - 1) + 1} - 1 - 2 \\
&= \binom{i + j + 2}{i + 1} + \binom{2n - i - j}{n - i} - 4.
\end{aligned}
$$

容易证明 $F(i, j) = F(j, i)$，这启发了我们对于一对 $(i, j)$ 和 $(j, i)$，只要令 $a_{i, j} = -a_{j, i}$，就可以不造成贡献，那么先填一个上三角矩阵，此时解决掉了 $n(n - 1)$ 个数，只剩下对角线上的数没有解决了。此时：

$$
\begin{aligned}
g &= \sum_{i = 0} ^ {n - 1} a_{i, i} F(i, i)
  \\ &= -\sum_{i = 0} ^ {n - 1} F(i, i). 
\end{aligned}
$$

$$
\begin{aligned}
\sum_{i = 0} ^ {n - 1} F(i, i) &= \sum_{i = 0} ^ {n - 1} \binom{2i + 2}{i + 1} + \sum_{i = 0} ^ n \binom{2(n - i)}{n - i} - 4n \\
&= 2\sum_{i = 0} ^ {n - 1} \binom{2i + 2}{i + 1} - 4n.
\end{aligned}
$$

如何抵消掉这个贡献呢？大胆尝试将次对角线上的 $-1$ 改成 $1$，造成的答案贡献为：

$$
\begin{aligned}
2\sum_{i = 0} ^ {n - 2} F(i + 1, i) &= 2 \sum_{i = 0} ^ {n - 2} \binom{2i + 3}{i + 1} + 2\sum_{i = 0} ^ {n - 2} \binom{2n - 2i - 1}{n - i} - 8(n - 1) \\
&= 4\sum_{j = 1} ^ {n - 1} \binom{2j + 1}{j} - 8(n - 1).
\end{aligned}
$$

此时你发现他和上面的答案形式非常相似！做个差：

$$
\begin{aligned}
\left(2\sum_{i = 0} ^ {n - 1} \binom{2i + 2}{i + 1} - 4n\right) - \left(4\sum_{j = 1} ^ {n - 1} \binom{2j + 1}{j} - 8(n - 1)\right)
&= \left(4\sum_{i = 0} ^ {n - 1} \binom{2i + 1}{i} - 4n\right) - \left(4\sum_{j = 1} ^ {n - 1} \binom{2j + 1}{j} - 8(n - 1)\right) \\
&= 4\left(\sum_{i = 0} ^ {n - 1} \binom{2i + 1}{i} - \sum_{i = 1} ^ {n - 1} \binom{2i + 1}{i}\right) + 4n - 8 \\
&= 4 \cdot \binom{1}{0} + 4n - 8 \\
&= 4n - 4.
\end{aligned}
$$

继续观察，我们大胆猜测还需要翻转一个对角线上的点，因为这样才更有可能产生一个一次多项式的贡献，这就相当于找一个 $(i, j)$ 使得 $F(i, j) = 2n - 2$。跑一下暴力可以找到一组 $(i, j) = (n - 1, 0)$。

这样就做完了，别忘了特判 $n < 3$ 的情况。

```cpp
/*
 * author: LostKeyToReach
 * created time: 2025-12-21 21:50:06
 */
#include <bits/stdc++.h>
#define int long long
#define vt std::vector
#define vi vt<int>
#define eb emplace_back
using ll = long long;
using pii = std::pair<int, int>;
#define all(x) (x).begin(),(x).end()
#define sz(x) ((int)(x).size())
#define S std::cin.tie(0)->sync_with_stdio(0)
#define chkmax(x, y) x = std::max(x, y)
#define chkmin(x, y) x = std::min(x, y)
int fio = (S, 0);
constexpr int N = 5e2 + 5;
char res[N][N];
int32_t main() {
    int n; std::cin >> n;
    if (n == 1) std::cout << "0\n";
    else if (n == 2) std::cout << "01\n01\n";
    else
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) {
            std::cout << (j > i || i == j + 1 || (i == n && j == 1));
        }
        std::cout << "\n";
    }
}
```

---

### 题解 4：题解：AT_agc075_a [AGC075A] Divide Grid

- 作者：lalaouye（UID 431289）
- 发布时间：2025-12-27 10:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n4047eos

喜欢这种 AT 风格的精巧的数学题，希望我以后能将它们作为我擅长的方面。

~~这题直接考虑打表，然后做完了~~。

首先偶数随便做。

对于奇数，我们思考一些比较简单的构造是否可行。

我们对于方阵的左上部分填白，右下部分填黑，现在我们考虑对角线怎么填。

显然一个位置不管填什么颜色方案都是一样的，不过这个贡献比较复杂，就算我们把它变成了一个组合数的形式。

我们果断转换视角，考虑对于每个位置，能否满足它到对角线的所有方案黑白方案一样。首先不难发现此时我们的总步数固定，然后我们有经典数学公式

$$\sum_{m=2k}\binom{n}{m}=\sum_{m=2k+1}\binom{n}{m}$$

这里只需要满足 $n>0$。于是我们对角线直接黑白相间染色即可。

证明考虑杨辉三角，每个 $\binom{n}{m}$ 会对 $\binom{n+1}{m+1}$ 和 $\binom{n+1}{m}$ 产生贡献，也就是对奇数位置偶数位置的贡献相同，那么每个 $n$ 奇数位置和和偶数位置和自然相等。

---

### 题解 5：AGC075A 题解

- 作者：Furioso_Slient（UID 1426094）
- 发布时间：2026-01-26 09:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/85xd0xzt

## 题意

构造一个 $n\times n$ 的 $01$ 矩阵，定义 $f(x)$ 为所有数字 $x$ 仅通过右移和下移到达其他数字 $x$ 的方案数总和。

你构造的矩阵需要满足 $f(1)=f(0)$ 这一条件。

## ~~套路~~题解

感觉 AGC 大部分的构造都是有套路的。

首先看一眼偶数，这个样例 2 的提示是有说法的，容易想到折半分，这样的话左边的不影响右边，右边也不影响左边。

但是奇数你显然不能这么干，然而直接上脑电波会很麻烦，考虑先暴力打个表看看。

先对 $n=3$ 打表试试，然后我们会发现他有几个可行解是团在一起的，一般像这种就很有说法，我们把它们单独提取出来：

```
110
110
000

111
100
100
```

然后我们对 $n=5$ 打表（太长了不放了），会发现有以下两个东西：

```
11110
11110
11000
11000
00000

11111
11100
11100
10000
10000
```

两种构造本质上其实一致，那我们根据这个东西去构造即可：

```cpp
void solve(){
	int n;
	cin>>n;
	if(n%2 == 0){//如果是偶数
		ffor(j,1,n){
			ffor(i,1,n){
      			if(i<=n/2)cout<<0;//对半分割
                else cout<<1;
      		}cout<<endl;
		}
		return ;
	}
    //否则，依据上文的规律进行构造
	int h=n;
	ffor(i,1,n){
		ffor(j,1,n){
			if(j<=h){
				cout<<0;
			}else cout<<1;
		}cout<<endl;
		if(i%2 == 1)h-=2;
	}
	return ;
}
```

所以打表在 AGC 里真的很好用！

---

