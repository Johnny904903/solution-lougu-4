# AT_arc147_c [ARC147C] Min Diff Sum

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc147_c

## 题目描述

有 $N$ 个人，编号为 $1,2,\ldots,N$，他们要被排列在数轴上。第 $i$ 个人的位置记为 $x_i$，其中 $x_i$ 必须是满足 $L_i \leq x_i \leq R_i$ 的整数。允许多个人站在同一个位置。

现在，将排列方式的**不满度**定义为：

> $ \displaystyle\sum_{i=1}^{N-1}\sum_{j=i+1}^{N}|x_j-x_i| $

请你求出所有可能的不满度中的最小值。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$  
> $L_1$ $R_1$  
> $L_2$ $R_2$  
> $\vdots$  
> $L_N$ $R_N$

## 输出格式

请输出最小的不满度。

## 样例

### 样例输入 #1

```text
3
1 3
2 4
5 6
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
3
1 1
1 1
1 1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
6
1 5
2 4
1 1
4 4
3 6
3 3
```

### 样例输出 #3

```text
15
```

## 提示

## 限制条件

- $2 \leq N \leq 3 \times 10^5$
- $1 \leq L_i \leq R_i \leq 10^7 \ (1 \leq i \leq N)$
- 所有输入均为整数

## 样例解释 1

如果取 $x_1=3, x_2=4, x_3=5$，则不满度为 $4$。无法使不满度小于 $3$，所以输出 $4$。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：[ARC147C] Min Diff Sum 题解

- 作者：灵茶山艾府（UID 266651）
- 发布时间：2023-10-18 20:58
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/rebvskd8

以下描述，下标从 $0$ 开始。

### 提示 1

设答案为 $s$。

假设 $x$ 是个有序数组（递增），那么绝对值符号可以去掉，从而化简公式：

$$
\begin{aligned}
s =\ &(n-1)(x[n-1]-x[0]) + (n-3)(x[n-2]-x[1]) + \cdots\\
=\ &\sum_{i=0}^{\lfloor n/2 \rfloor-1}  (n-1-2i)(x[n-1-i]-x[i])
\end{aligned}
$$

### 提示 2

既然 $x$ 有序很有用，那么怎样可以「把 $x$ 排序」呢？

或者想一想，$x[0]$ 在哪个区间？$x[n-1]$ 在哪个区间？

如果把这些闭区间粗略地排序，那么 $R[i]$ 越小的区间应该越靠左排，$L[i]$ 越大的区间应该越靠右排。

### 提示 3

为了让 $s$ 尽量小，$x[0]$ 要尽量大，$x[n-1]$ 要尽量小。

$x[0]$ 最大是多少？$x[n-1]$ 最小是多少？

最小的 $R[i]$ 即为最大的 $x[0]$。

最大的 $L[i]$ 即为最小的 $x[n-1]$。

如果 $x[0] < x[n-1]$，那么去掉这两个数（区间），问题变成一个规模更小（$n-2$）的子问题。

否则，这些区间的交集不为空，所有 $x[i]$ 都可以取到同一个数。

```go
package main
import("bufio";."fmt";"os";"sort")

func main() {
	in := bufio.NewReader(os.Stdin)
	var n, ans int
	Fscan(in, &n)
	l := make([]int, n)
	r := make([]int, n)
	for i := range l {
		Fscan(in, &l[i], &r[i])
	}
	sort.Sort(sort.Reverse(sort.IntSlice(l))) // 从大到小排
	sort.Ints(r) // 从小到大排
	for i := 0; l[i] > r[i]; i++ {
		ans += (n - 1 - i*2) * (l[i] - r[i])
	}
	Print(ans)
}
```

时间复杂度：$\mathcal{O}(n\log n)$。瓶颈在排序上。

---

### 题解 2：题解：AT_arc147_c [ARC147C] Min Diff Sum

- 作者：dyc2022（UID 504093）
- 发布时间：2024-10-17 18:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dzkbjddo

一个妙的题。

首先，式子里面有一个很烦的绝对值。考虑将绝对值去掉，这样就可以用一个多项式来表达它，从而也好求每个元素的贡献。

我们注意到，当我们得到 $a$ 序列后，答案是和其顺序无关的。因此，我们令 $\{b_1,b_2,\dots,b_n\}$ 为将序列 $\{a_1,a_2,\dots,a_n\}$ 升序排序得到的序列。则我们可以把绝对值去掉：

$$\sum_{i=1}^{n}\sum_{j=i+1}^{n} \left| a_i - a_j \right| = \sum_{i=2}^{n}\sum_{j=1}^{i-1} (b_i - b_j)$$

进一步化开，观察每一个 $b_i$ 的贡献（即其系数），得：

$$\sum_{i=1}^{\frac{n}{2}}(n-i \times 2 + 1)(b_{n-i+1} - b_i)$$

那么我们就可以贪心地赋值了。我们想要让 $b_{n-i+1}$ 尽可能小，$b_i$ 尽可能大。所以，我们可以将题目给的区间进行排序，按左端点降序，右端点升序分别排一次。然后直接选端点就能得到最小的代价。

那么这题就做完了，代码奇短：

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
#define N 300006
using namespace std;
int n,l[N],r[N],ans;
main()
{
	scanf("%lld",&n);
	for(int i=1;i<=n;i++)scanf("%lld%lld",&l[i],&r[i]);
	sort(l+1,l+1+n,[](int x,int y){return x>y;}),sort(r+1,r+1+n);
	for(int i=1;i<=n&&l[i]>r[i];i++)ans+=(n-2*i+1)*(l[i]-r[i]);
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 3：题解：AT_arc147_c [ARC147C] Min Diff Sum

- 作者：Aohana（UID 1343201）
- 发布时间：2026-09-15 17:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2j12hroo

### Solution

首先，式子里面有绝对值，那我们就要拆掉绝对值。

不难发现，只要我们得到了答案序列，他的顺序是无关的，所以我们可以直接升序排序。

记排序后的序列是 $a$，那么我们所求的答案就是：

$$
\begin{align*}
\sum_{i = 1}^{n - 1} \sum_{j = i + 1}^{n}|x_j - x_i| &= \sum_{i = 2}^n \sum_{j = 1}^{i - 1}(a_i - a_j) \\

&= \sum_{i = 2}^n \sum_{j = 1}^{i - 1} a_i - \sum_{i = 2}^n \sum_{j = 1}^{i - 1} a_j\\

&= \sum_{i = 2}^n (i - 1) \times a_i- \sum_{i = 1}^{n - 1}(n - i) \times a_i\\

&= \sum_{i = 2}^{n - 1} (i - 1) \times a_i -\sum_{i = 2}^{n - 1}(n - i) \times a_i + (n - 1) \times a_n - (n-1) \times a_1\\

&=\sum_{i = 2}^{n - 1} (2 \times i - n - 1) \times a_i + (n - 1) \times (a_n - a_1)\\

&= \sum_{i = 1}^n (2 \times i - n - 1) \times a_i\\

&= \sum_{i = 1}^{\frac{n}{2}} (2 \times i - n - 1) \times (a_i - a_{n - i + 1})

\end{align*}
$$

那么想要最小化这个式子，就要让 $a_i$ 尽可能大，$a_{n - i + 1}$ 尽可能小。

那我们就可以把区间先右端点升序排序，再按左端点降序排一次，直接选端点就最小了。

```
#include <cstdio>
#include <cstring>
#include <iostream>
#include <algorithm>

using namespace std;

typedef long long LL;

const int N = 300010;

int n;
int l[N], r[N];
LL res;

int main()
{
	scanf("%d", &n);
	for (int i = 1; i <= n; i ++ ) scanf("%d%d", &l[i], &r[i]);
	
	sort(r + 1, r + 1 + n);
	sort(l + 1, l + 1 + n);
	reverse(l + 1, l + 1 + n);
	
	for (int i = 1; i <= n / 2 && l[i] >= r[i]; i ++ ) res += (LL)(2 * i - n - 1) * (r[i] - l[i]);
	
	printf("%lld\n", res);
	return 0;
}
```

---

### 题解 4：题解：AT_arc147_c [ARC147C] Min Diff Sum

- 作者：zhangzirui66（UID 1137373）
- 发布时间：2026-06-03 23:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tx1u45px

绝对值不好做，先排序，将排序后的数组称为 $b$ 数组。
$$
\begin{align*}
\sum_{i=1}^{n-1}\sum_{j=i+1}^{n}|x_j-x_i|&=\sum_{i=2}^n\sum_{j=1}^{i-1}(b_i-b_j) \\
&=\sum_{i=2}^n\sum_{j=1}^{i-1}b_i-\sum_{i=2}^n\sum_{j=1}^{i-1}b_j\\
&=\sum_{i=2}^n(i-1)\times b_i-\sum_{j=1}^{n-1}\sum_{i=j+1}^nb_j\\
&=\sum_{i=2}^n(i-1)\times b_i-\sum_{i=1}^{n-1}(n-i)\times b_i\\
&=\sum_{i=2}^{n-1}(i-1)\times b_i-\sum_{i=2}^{n-1}(n-i)\times b_i+(n-1)\times b_n-(n-1)\times b_1\\
&=\sum_{i=2}^{n-1}(2\times i-n-1)\times b_i+(n-1)\times (b_n-b_1)\\
&=\sum_{i=1}^n(2\times i-n-1)\times b_i
\end{align*}
$$
这个式子非常美妙，我们会发现前半部分它的系数是负的，后半部分是正的，那么让前面用大的，后面用小的就行了，代码非常简单，配对即可。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
bool Begin;
const int inf = 0x3f3f3f3f3f3f3f3f, MAX_Memory = 256;
int n, vis[1000005];
priority_queue<pair<int, int> > l;
priority_queue<pair<int, int>, vector<pair<int, int> >, greater<pair<int, int> > > r;
void Solve(int Case){
	cin >> n;
	for(int i = 1; i <= n; i ++){
		int x, y; cin >> x >> y;
		l.push({x, i}); r.push({y, i});
	}
	int ans = 0;
	for(int i = 1; i <= n / 2 && l.size() && r.size() && r.top().first < l.top().first; i ++){
		vis[l.top().second] = vis[r.top().second] = 1;
		ans += (r.top().first - l.top().first) * (2 * i - n - 1);
		while(l.size() && vis[l.top().second]) l.pop();
		while(r.size() && vis[r.top().second]) r.pop();
	}
	cout << ans * 2;
}
bool End;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int t = 1;
	// cin >> t;
	for(int i = 1; i <= t; i ++){
		Solve(i);
	}
	cerr << "\nMemory Limit: " << abs(&End - &Begin) / 1048576 << "MB / " << MAX_Memory << "MB";
	if(abs(&End - &Begin) > MAX_Memory * 1048576) cerr << "\nMemory is Not Enough!"; return 0;
}
```

---

### 题解 5：[ARC147C] Min Diff Sum 题解

- 作者：ToBeDetermined（UID 725640）
- 发布时间：2025-05-26 19:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u6eyulti

本文提供一种另类做法。~~虽然我的代码从实现以及常数上都更劣一些。~~

考虑原式的几何意义，即在数轴上的 $n$ 个区间内各选一个点使得这 $n$ 个点两两距离之和最小。

考虑什么时候距离之和最小，显然是所有点都尽量向某一个位置靠拢时。所以钦定中心点，让其它所有点都尽量向这个点靠拢，再暴力计算贡献。时间复杂度 $O(n^2V)$。

注意到，中心点取在非端点显然时不会更优，所以可以离散化。时间复杂度 $O(n^3)$ 。

现在考虑优化计算原式的过程。考虑拆贡献。$n$ 个点把数轴分成 $n - 1$ 条线段（以及两条射线）,那么第 $i$ 条线段就会被计算 $i \cdot (n - i)$ 次。这是显然的。那么我们可以现将这 $n$ 个点排序，再按上述过程计算。时间复杂度 $O(n^2 \log n)$。

容易发现，在中心点移动的过程中，有许多点的位置并不会随着中心点位置的改变而改变，所以考虑动态维护每个点的位置以及贡献。设当前中心点位置为 $pos$，可以把 $n$ 个点分成 $3$ 段：

- $r_i \lt pos$，这些点的位置固定在了 $r_i$，不会再改变。

- $l_i \le pos \le r_i$，这些点的位置会随着中心点位置的改变而改变，且它们的位置都是 $pos$。

- $pos \lt l_i$，这些点的位置暂时固定在了 $l_i$。

那么我们可以动态维护这三段的端点。当 $pos$ 遇到了一个左端点时，相当于将一个点从第三段移到第二段；当 $pos$ 遇到了一个右端点时，相当于把一个点从第二段移到了第一段。

在此同时，动态维护每段内部的贡献。第一三段的贡献只需要在遇到端点时更新，第二段内部显然没有贡献。$总贡献 = 第一段的贡献 + 一二段交界处贡献 + 二三段交界处贡献 + 第三段的贡献$。

于是这道题就做完了。

[提交记录](https://atcoder.jp/contests/arc147/submissions/66184899)。

---

### 题解 6：ARC147C

- 作者：analysis（UID 945646）
- 发布时间：2024-01-24 12:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uso8zqvl

好久没打 ARC 了，谁便选了一道题写了一下，还是比较好想的。

显然：

$$
ans = \sum_{i=2}^{n}\sum_{j=1}^{i-1}a_i-a_j
$$

$A\{a_i\}$ 是 $X\{x_i\}$ 排序后的序列。

然后观察一下，发现：

$$
ans = (n-1)(a_n - a_1) + (n-3)(a_{n-1}-a_{2}) + \cdots
$$

所以左边贪心的取能取得的最大值，右边贪心的取能取得最小值一定最优。

然后特殊的，左边取到的值如果不比右边取到的值小，剩下位置都可以取到一起，此时贡献为 $0$。

记得开 `long long`。

```cpp
#include<bits/stdc++.h>
#define int long long
#define pii pair<int,int>
using namespace std;
bool vis[300005];
priority_queue<pii> ql;
priority_queue<pii,vector<pii>,greater<pii> > qr;
int n;
signed main()
{
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        int l,r;
        cin>>l>>r;
        qr.push(pii(r,i));
        ql.push(pii(l,i));
    }
    int ans = 0;
    while(1)
    {
        while(!qr.empty() && vis[qr.top().second])qr.pop();
        while(!ql.empty() && vis[ql.top().second])ql.pop();
        if(qr.top().first >= ql.top().first)break;
        int x = qr.top().second,y = ql.top().second;
        vis[x] = vis[y] = 1;
        ans += (n-1) * (ql.top().first - qr.top().first);
        n -= 2;
        ql.pop();
        qr.pop();
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 7：[ARC147C] Min Diff Sum 题解

- 作者：Phartial（UID 376161）
- 发布时间：2022-12-07 13:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fov5p8y4

考虑最终答案中，最左端和最右端的两个数，这两个数应该尽量往中间走，因为这样肯定能使答案更优。

最左端最大只能取到最小的右端点，因为再往右的话最小的右端点对应的区间对应的数就肯定会落在最左端的左边，这是不可以的。

同理，最右端最小只能取到最大的左端点。

可以发现定下这两个点后，剩下的点对答案的贡献就是这两个点的距离。所以把这一部分加上后问题就变成了一个 $n'=n-2$ 的子问题，递归处理即可。

细节：如果最右端小于最左端，那么说明所有区间都有交，直接在交区间里选一个点，让所有数都等于这个点即可，贡献为 $0$。

实现时可以把左端点和右端点单独排序，循环扫一遍即可。

```cpp
#include <algorithm>
#include <iostream>

using namespace std;
using LL = long long;
using Pii = pair<int, int>;

const int kN = 3e5 + 1;

int n;
Pii a[kN], b[kN];
LL ans;

int main() {
  ios_base::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n;
  for (int i = 1; i <= n; ++i) {
    cin >> a[i].first >> a[i].second;
    b[i] = a[i];
  }
  sort(a + 1, a + n + 1, [](Pii i, Pii j) { return i.first > j.first; });
  sort(b + 1, b + n + 1, [](Pii i, Pii j) { return i.second < j.second; });
  for (int i = 1; i <= n && a[i].first > b[i].second; ++i) {
    ans += 1LL * (a[i].first - b[i].second) * (n - i - i + 1);
  }
  cout << ans;
  return 0;
}
```

---

### 题解 8：ARC147C 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2022-12-06 22:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v2xl0tmu

# ARC147C 题解

## 思路分析

考虑最大的 $L$ 值所属的线段 $x$ 和最小的 $R$ 值所属的线段 $y$

- 如果 $L_x\le R_y$

显然，所有点都可以塞到中间的某一个点去，此时答案为 $0$

- 如果 $L_x>R_y$

此时考虑区间 $[R_y,L_x]$，假设区间 $i$ 选择的点为 $p_i$

注意到 $p_y\le R_y<L_x\le p_x$，因此所有区间都可以放到 $[p_y,p_x]$ 中，故此时的答案为，其中 $f$ 为剩下 $n-2$ 条线段的答案：

$$
\begin{aligned}
f+|p_x-p_y|+\sum_{i=1}^{n,i\neq l,r} |p_i-p_x|+|p_i-p_y|
&=f+(p_x-p_y)(n-1)\\
&\ge f+(L_x-R_y)(n-1)
\end{aligned}
$$

因此每次递归求解剩下的线段即可，分别对 $L,R$ 降序和升序排序，则第 $i$ 组对答案的贡献是 $f_i=(l_i-r_i)(n-i\times 2+1)$

$$
\text{Answer}=\sum_{i=1}^{n} [f_i>0]\times f_i
$$

直接计算，时间复杂度 $\Theta(n\log n)$

## 代码呈现

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN=3e5+1;
int l[MAXN],r[MAXN];
signed main() {
	int n,res=0;
	scanf("%lld",&n);
	for(int i=1;i<=n;++i) scanf("%lld%lld",&l[i],&r[i]);
	sort(l+1,l+n+1,greater<int>());
	sort(r+1,r+n+1,less<int>());
	for(int i=1;i<=n&&n-i*2+1>0&&l[i]-r[i]>0;++i) res+=(l[i]-r[i])*(n-i*2+1);
	printf("%lld\n",res);
	return 0;
} 
```

---

### 题解 9：题解：AT_arc147_c [ARC147C] Min Diff Sum

- 作者：TP2010（UID 1636468）
- 发布时间：2026-10-12 08:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/glr6jsjk

$$
\gdef\op#1{\operatorname{#1}}

\gdef\mat#1{\begin{bmatrix}#1\end{bmatrix}}

\gdef\cases#1{\begin{cases}#1\end{cases}}

\gdef\aligned#1{\begin{aligned}#1\end{aligned}}

\global\let\xrt\xrightarrow

\gdef\mt#1{\mathtt{#1}}

\gdef\floor#1{\lfloor#1\rfloor}

\gdef\ceil#1{\lceil#1\rceil}

\gdef \C#1#2{\binom{#1}{#2}}

\let*\times 

$$

> 怎么又是做不倒的题

先尝试观察式子最后的形态。

我们可以考虑把 $x$ 数组升序排列得到一个 $a$ 数组，则：

$$
\aligned{
S&=\sum_{i=1}^{n-1}\sum_{j=i+1}^n|x_i-x_j|\\&=

\sum_{i=2}^n\sum_{j=1}^{i-1}(a_i-a_j)\\&=

\sum_{i=1}^{\frac{n}{2}}(n-2i+1)(a_{n-i+1}-a_i)
}
$$

然后就会变成最小化 $a_{n-i+1}-a_i$。

那么，我们就要让作为 $a_{n-i+1}$ 的数都选 $L$，作为 $a_i$ 的数都选 $R$。

但是，我们并不知道最终什么是 $a_i,a_{n-i+1}$。

这里考虑贪心选取。

我们让 $L$ 降序排列，$R$ 升序排列，贪心地考虑让 $L,R$ 的靠前的某些数分别成为 $a_{n-i+1},a_{i}$。

我们考虑直接让前面地 $L,R$ 从前往后对位匹配成 $a_{n-i+1}-a_i$，直到 $L_i\le R_i$。

那么可以看出由于前面保证了 $L_i>R_i$，则前面不会出现 $L,R$ 来自同一区间的问题，而且目前地 $a_{n-i+1}$ 确实都大于 $a_i$，而且分别都是有序的。

对于剩下没有选到的区间，可以知道不会出现有 $L>R$ 的情况，换言之，它们之间都是相交的，我们直接令它们取同一个位置即可。

复杂度 $O(n\log n)$。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define LG(x) (31^__builtin_clz(x))
#define ll long long 
#define pii pair<int,int>
#define x first
#define y second
const int N=300005,mod=998244353;

namespace Fastio{
    #define SIZIO (1<<22)
    #define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
    #define pc(c) ((wrp==wbuf+SIZIO)&&(fwrite(wbuf,1,SIZIO,stdout),wrp=wbuf),(*wrp++)=c)
    char buf[SIZIO+1],*rp1,*rp2;
    char wbuf[SIZIO+1],*wrp=wbuf;
    inline int read(){
        int d=0,f=0;char ch=gc();
        while (!isdigit(ch)) f|=(ch=='-'),ch=gc();
        while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
        return f?-d:d;
    }
    inline void read(char &c){c=gc();while(c<33||c>126) c=gc();}
    inline void cmax(int &x,int y) {(x<y)&&(x=y);} 
    inline void cmin(int &x,int y) {(x>y)&&(x=y);} 
};using namespace Fastio;
inline void add(int &x,int y) {x+=y;(x>=mod)&&(x-=mod);}

int n,l[N],r[N];
ll ans;
signed main(){
    n=read();
    for (int i=1;i<=n;i++) l[i]=read(),r[i]=read();
    sort(l+1,l+n+1,greater<int>()),sort(r+1,r+n+1);
    for (int i=1;i<=n/2&&l[i]>r[i];i++) ans+=1ull*(n-i*2+1)*(l[i]-r[i]);
    printf("%lld\n",ans);
    return 0;
}
```
:::

---

### 题解 10：题解：AT_arc147_c [ARC147C] Min Diff Sum

- 作者：终焉折枝（UID 837396）
- 发布时间：2026-09-28 15:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1p3hg2x4

## AT_arc147_c *1704

[C - Min Diff Sum](https://atcoder.jp/contests/arc147/tasks/arc147_c)

求 $\sum_{i = 1} ^ {n - 1} \sum_{j = i + 1} ^ n |x_j - x_i|$，其中 $x_i \in [L_i, R_i]$。

$1 \le n \le 3 \times 10 ^ 5$。

---

我们可以先把所有线段的端点取出来，可以得到 $2n$ 个点，我们将其排序，取出 $n $ 或 $n + 1$ 个点的位置作为中位数，

对于每一个线段我们取值都尽可能靠近这个中位数，clamp 一下，得到的值 $x_i$，就已经确定了，最终计算答案，推一下式子，由于 $x_i$ 我们已经排过序了，因此有：

$$
\sum_{i = 1} ^ {n - 1} \sum_{j = i + 1} ^ n (x _ j - x_i)\\
= \sum_{i = 1} ^ {n - 1} (\sum_{j = i + 1} ^ n x_j - (n - i)x_i)\\
= \sum_{i = 1} ^ {n - 1} \sum_{j = i + 1} ^ n x_j - \sum_{i = 1} ^ {n - 1}(n - i)x_i\\
= \sum (i - 1) x_i - \sum (n - i)x_i\\
= \sum(2i - n - 1)x_i
$$

于是我们就可以 $\mathcal{O}(n)$ 的计算答案。

:::info[为什么这样是对的？]
首先我们考虑对于区间上的点来说，如果不是范围，取中位数一定是最优的，我们参考这个，如果选出的所有端点里面排名位于 $n$ 和 $n + 1$ 之间的都可以当我们划分的中位数，换言之，以 $x$ 作为标准，$x \in [b_{n}, b_{n + 1}]$（$b$ 是排好序的端点）算出的答案实际上都是对的，因为你左右移动对于当前段是没有影响的，对于左右的影响又是抵消的，因此正确。
:::

时间复杂度 $\mathcal{O}(n \log n)$。

---

### 题解 11：题解：AT_arc147_c [ARC147C] Min Diff Sum

- 作者：QiuOutlook（UID 935829）
- 发布时间：2026-09-05 18:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vitaic1t

很好的一道推式子题。

观察题目，根据直觉可以想到令左侧的点尽可能取 $R_i$，右侧的点尽可能取 $L_i$，可以让点更加聚集，从而答案更小。对这一点进行证明：

考虑将赋值好的 $x$ 数组升序排序，得到数组 $a$，那么绝对值都可以去掉：
$$ \begin{aligned}
\displaystyle\sum_{i=1}^{n-1}\sum_{j=i+1}^n |x_j-x_i|
&=\sum_{i=2}^n\sum_{j=1}^{i-1} (a_i-a_j)\\ 
&=\sum_{i=1}^{\frac{n}{2}}(n-2 \times i+1)(a_{n-i+1}-a_{i})

\end{aligned}$$

对于每一个 $i$，需要让 $a_{n-i+1}-a_{i}$ 最小，也就是刚刚说到的结论。那么只要排序一下就可以赋值了。

在实现上，可以直接对左右端点排序（其它题解没有解释为什么），令降序排序后 $L$ 数组为 $l$，升序排列后 $R$ 数组为 $r$，那么当 $L_i>R_i$ 时两个端点不可能同属一个区间（这是显然的）；而 $L_i \le R_i$ 时，说明剩下所有区间都存在一个交 $[L_i, R_i]$，那么只要取任意一个区间内的数就行了，这部分的答案为 $0$。

以及，不开 `long long` 见祖宗，尤其注意循环统计时，相乘前要转成 `long long`。

代码如下：
```cpp
#include<bits/stdc++.h>

int main(){
    int n;
    std::cin>>n;
    std::vector<long long> l(n+1),r(n+1);
    for(int i=1;i<=n;++i){
        std::cin>>l[i]>>r[i];
    }

    std::sort(l.begin()+1,l.end(),std::greater<long long>());
    std::sort(r.begin()+1,r.end());

    long long ans=0;
    for(long long i=1;i<=n&&l[i]>r[i];++i){
        ans+=1ll*(n-i*2+1)*(l[i]-r[i]);
    }
    std::cout<<ans;
    return 0;
}
```

---

