# AT_abc268_f [ABC268F] Best Concatenation

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc268_f

## 题目描述

给定 $N$ 个仅由数字 $1$ 到 $9$ 以及 `X` 组成的字符串 $S_1, S_2, \ldots, S_N$。

你可以任选一个 $1$ 到 $N$ 的排列 $P = (P_1, P_2, \ldots, P_N)$，并将字符串 $S_{P_1}, S_{P_2}, \ldots, S_{P_N}$ 按顺序连接，得到字符串 $T = S_{P_1} + S_{P_2} + \cdots + S_{P_N}$。这里的 $+$ 表示字符串的连接操作。

然后，对字符串 $T = T_1T_2\ldots T_{|T|}$ 计算其“得分”（$|T|$ 表示 $T$ 的长度）。
$T$ 的得分从 $0$ 开始，按照以下 $9$ 个步骤计算：

- 对于所有满足 $1 \leq i < j \leq |T|$ 且 $T_i = $ `X` 且 $T_j = $ `1` 的整数对 $(i, j)$，每对使得得分加 $1$。
- 对于所有满足 $1 \leq i < j \leq |T|$ 且 $T_i = $ `X` 且 $T_j = $ `2` 的整数对 $(i, j)$，每对使得得分加 $2$。
- 对于所有满足 $1 \leq i < j \leq |T|$ 且 $T_i = $ `X` 且 $T_j = $ `3` 的整数对 $(i, j)$，每对使得得分加 $3$。
- $\cdots$
- 对于所有满足 $1 \leq i < j \leq |T|$ 且 $T_i = $ `X` 且 $T_j = $ `9` 的整数对 $(i, j)$，每对使得得分加 $9$。

请输出在任意选择排列 $P$ 时，$T$ 的得分可能取得的最大值。

## 输入格式

输入按以下格式从标准输入读入。

> $N$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3
1X3
59
XXX
```

### 样例输出 #1

```text
71
```

### 样例输入 #2

```text
10
X63X395XX
X2XX3X22X
13
3716XXX6
45X
X6XX
9238
281X92
1XX4X4XX6
54X9X711X1
```

### 样例输出 #2

```text
3010
```

## 提示

### 数据范围

- $2 \leq N \leq 2 \times 10^5$
- $N$ 为整数
- $S_i$ 是仅由数字 $1$ 到 $9$ 以及 `X` 组成的字符串，长度至少为 $1$
- $S_1, S_2, \ldots, S_N$ 的总长度不超过 $2 \times 10^5$

### 样例解释 1

当 $P = (3, 1, 2)$ 时，$T = S_3 + S_1 + S_2 = $ `XXX1X359`。此时，$T$ 的得分如下计算：

- 满足 $1 \leq i < j \leq |T|$ 且 $T_i = $ `X` 且 $T_j = $ `1` 的整数对 $(i, j)$ 有 $3$ 个；
- 满足 $1 \leq i < j \leq |T|$ 且 $T_i = $ `X` 且 $T_j = $ `3` 的整数对 $(i, j)$ 有 $4$ 个；
- 满足 $1 \leq i < j \leq |T|$ 且 $T_i = $ `X` 且 $T_j = $ `5` 的整数对 $(i, j)$ 有 $4$ 个；
- 满足 $1 \leq i < j \leq |T|$ 且 $T_i = $ `X` 且 $T_j = $ `9` 的整数对 $(i, j)$ 有 $4$ 个。

因此，$T$ 的得分为 $1 \times 3 + 3 \times 4 + 5 \times 4 + 9 \times 4 = 71$，这也是可能取得的最大值。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：[ABC268F] Best Concatenation 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2022-10-28 20:15
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/gsk2ndzl

首先，我们定义一个函数 $f(S)$ 表示字符串 $S$ 的得分。

其次，本题的得分计算有一个性质：

对于字符串 $S_i,S_j$，用 $+$ 表示字符串的连接操作，那么对于每两个相邻的字符串 $S_i$ 和 $S_j$，如果 $f(S_i+S_j)<f(S_j+S_i)$，那么将 $S_i$ 排在 $S_j$ 前一定是优的。

::::info[证明]
定义 $S_i\prec S_j$ 当且仅当 $f(S_i+S_j)<f(S_j+S_i)$，则需要证明 $\prec$ 是一个全序。

记 $X_i$ 为 $S_i$ 中出现的 `X` 的数量，$Y_i$ 为 $S_i$ 中出现的数字的和。

根据定义容易得到 $f(S_i+S_j)=f(S_i)+f(S_j)+X_iY_j$，于是对于两个串 $S_i\prec S_j\Rightarrow\frac{Y_i}{X_i}>\frac{Y_j}{X_j}$（对于 $X_i=0$ 的情况讨论发现仍然满足下面的条件），进而得到若对于 $1\le i,j,k\le n$，$S_i\prec S_j\land S_j\prec S_k$，那么 $S_i\prec S_k$。即 $\prec$ 是一个全序。
::::

进一步地，根据上面的证明，发现对于 $S_i$ 和 $S_j$，直接比较 $X_iY_j$ 和 $X_jY_i$ 的大小就行了。可以利用 `std::sort`，按这个方法排个序再连接起来计算答案就行。

放代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
main(){
  ios::sync_with_stdio(false);
  cin.tie(0); cout.tie(0);
  int n; cin>>n;
  vector<string> s(n);
  for(auto &i:s)cin>>i;
  vector<int> x(n),y(n),p(n);
  for(int i=0;i<n;i++)
    for(char j:s[i])j=='X'?x[i]++:y[i]+=j-48;
  iota(p.begin(),p.end(),0);
  sort(p.begin(),p.end(),[&](int a,int b){
    return x[a]*y[b]>y[a]*x[b];
  }); // 按照上面所述的方法排序
  string g;
  for(int i:p)g+=s[i]; // 连接
  int cx=0,c=0;
  for(char i:g)i=='X'?cx++:c+=cx*(i-48); // 模拟题意计算答案
  cout<<c<<endl;
  return 0;
}
```

---

### 题解 2：[ABC268F] Best Concatenation 题解

- 作者：Tsawke（UID 362938）
- 发布时间：2023-01-18 18:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/suunozu7

#  [[ABC268F] Best Concatenation](https://www.luogu.com.cn/problem/AT_abc268_f) Solution

[TOC]

## [更好的阅读体验戳此进入](http://blog.tsawke.com?t=ABC268F)

## 题面

给定 $ n $ 个由 `X` 和数字构成的字符串，你需要对其进行排列并拼接成新的字符串 $ T $ 以最大化其分数。定义其分数为对于字符串中每一个数字，使数字对应的数值乘上其之前 `X` 的数量，并求和。输出分数最大值。

## Solution

首先一个显然的结论即为对于题目定义的分数，同一字符串内部的 `X` 对其数字的贡献，与字符串在排列中的顺序无关。

于是我们考虑其它字符串的 `X` 对字符串数字的贡献，我们考虑字符串 $ S_i, S_j $，令 $ cnt_i $ 表示字符串 $ i $ 中 `X` 的数目，令 $ sum_i $ 表示字符串 $ i $ 中所有数字数值之和。显然若 $ S_i $ 在 $ S_j $ 之前，$ j $ 对 $ i $ 无贡献，$ i $ 对 $ j $ 的贡献为 $ cnt_i \times sum_j $。反之则为 $ cnt_j \times sum_i $。

则不难想到若我们要将 $ S_i $ 放在 $ S_j $ 之前，那么一定有这样的贡献更大一些，即 $ cnt_i \times sum_j \gt cnt_j \times sum_i $。

所以我们直接考虑对字符串进行排序，比较规则则按照刚才的式子跑一下即可。

同时我们也可以从意义上感性理解，显然只有前面的 `X` 对后面的数字产生贡献，所以我们将 `X` 更多数字更少的放在前面，则 $ \dfrac{cnt_i}{sum_i} $ 可以作为一个类似估价函数的作用进行排序，转换一下即我们刚才证明的上式。

同时对于此贪心的证明，考虑若满足偏序关系 $ S_1, S_2 $ 和 $ S_2, S_3 $，那么一定也有 $ cnt_1 \times sum_3 \gt cnt_3 \times sum_1 $，所以也有偏序关系 $ S_1, S_3 $，也就是 $ S_1, S_2, S_3 $，扩展到整个序列依然满足。

存在双倍经验 [LG-P1080 [NOIP2012 提高组] 国王游戏](https://www.luogu.com.cn/problem/P1080)。

## Code

```cpp
#define _USE_MATH_DEFINES
#include <bits/stdc++.h>

#define PI M_PI
#define E M_E
#define npt nullptr
#define SON i->to
#define OPNEW void* operator new(size_t)
#define ROPNEW void* Edge::operator new(size_t){static Edge* P = ed; return P++;}

using namespace std;

mt19937 rnd(random_device{}());
int rndd(int l, int r){return rnd() % (r - l + 1) + l;}
bool rnddd(int x){return rndd(1, 100) <= x;}

typedef unsigned int uint;
typedef unsigned long long unll;
typedef long long ll;
typedef long double ld;

template < typename T = int >
inline T read(void);

int N;
struct Node{string S; int sum, cnt;}d[210000];
ll ans(0);

int main(){
    N = read();
    for(int i = 1; i <= N; ++i){
        cin >> d[i].S;
        for(auto c : d[i].S)
            if(c == 'X')++d[i].cnt;
            else d[i].sum += c - '0';
    }sort(d + 1, d + N + 1, [](const Node &a, const Node &b)->bool{return (ll)a.sum * b.cnt < (ll)b.sum * a.cnt;});
    ll cur(0);
    for(int i = 1; i <= N; ++i)
        for(auto c : d[i].S)
            if(c == 'X')++cur;
            else ans += cur * (c - '0');
    printf("%lld\n", ans);
    fprintf(stderr, "Time: %.6lf\n", (double)clock() / CLOCKS_PER_SEC);
    return 0;
}

template < typename T >
inline T read(void){
    T ret(0);
    int flag(1);
    char c = getchar();
    while(c != '-' && !isdigit(c))c = getchar();
    if(c == '-')flag = -1, c = getchar();
    while(isdigit(c)){
        ret *= 10;
        ret += int(c - '0');
        c = getchar();
    }
    ret *= flag;
    return ret;
}
```

## UPD

update-2023_01_18 初稿

---

### 题解 3：ABC268F Best Concatenation 题解

- 作者：DengDuck（UID 501947）
- 发布时间：2022-10-21 20:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hvst97m9

注意到对于一个字符串，其内部的得分不因排序而改变，所以提前算出，接下来只需要看字符串之间的得分了。

我们考虑贪心解决问题，如何排序？

假设当前是最优排序，我们将某两个相邻的字符串 $i$ 和 $i+1$ 调换位置，显然不会干扰到与其他字符串之间的得分，所以我们把目光聚焦这两个字符串。

最优排序的得分应该更高，所以应该有：

$$
a_ib_{i+1} \leq b_ia_{i+1}
$$

解释以下，$b_i$ 表示第 $i$ 个字符串中 X 的数量， $a_i$ 表示第 $i$ 个字符串的数字之和。

左边是调换后的得分，右边是调换前的得分。

所以我们得到了字符串的排序方式。

然后计算即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
struct node
{
    long long a,b;
}a[200005];
long long n,ans,t;
string s;
bool cmp(node x,node y)
{
    return x.a*y.b<x.b*y.a;
}
int main()
{
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        cin>>s;
        for(auto j:s)
        {
            if(j=='X')
            {
                a[i].b++;
            }
            else
            {
                a[i].a+=j-'0';
                ans+=a[i].b*(j-'0');
            }
        }
    }
    sort(a+1,a+n+1,cmp);
    for(int i=1;i<=n;i++)
    {
        ans+=t*a[i].a;
        t+=a[i].b;
    }
    cout<<ans<<endl;
}
```

---

