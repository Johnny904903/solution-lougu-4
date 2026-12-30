# AT_arc092_c [ARC092E] Both Sides Merger

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc092_c

## 题目描述

你有一个长度为 $N$ 的数列 $a_1,\ a_2,\ ...,\ a_N$。

你需要不断重复以下操作，直到数列的长度变为 $1$：

- 首先，从数列中选择一个元素。
- 如果该元素在数列的两端，则将其删除。
- 如果该元素不在数列的两端，则将其替换为其左右相邻元素之和，然后删除这两个相邻元素。

你希望最终数列中唯一剩下的元素的值最大。请输出最终数列元素的最大值，以及实现该最大值的操作步骤。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $a_1$ $a_2$ $...$ $a_N$

## 输出格式

- 第 $1$ 行输出最终数列元素的最大值。
- 第 $2$ 行输出操作的总次数。
- 接下来的每一行，第 $i$ 行（$i$ 从 $1$ 到操作次数），输出第 $i$ 次操作时所选择的元素在当前数列中的位置（从左到右编号）。

如果存在多种实现最大值的操作方案，输出其中任意一种即可。

## 样例

### 样例输入 #1

```text
5
1 4 3 7 5
```

### 样例输出 #1

```text
11
3
1
4
2
```

### 样例输入 #2

```text
4
100 100 -1 100
```

### 样例输出 #2

```text
200
2
3
1
```

### 样例输入 #3

```text
6
-1 -2 -3 1 2 3
```

### 样例输出 #3

```text
4
3
2
1
2
```

### 样例输入 #4

```text
9
1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000
```

### 样例输出 #4

```text
5000000000
4
2
2
2
2
```

## 提示

## 限制

- 输入均为整数。
- $2 \leq N \leq 1000$
- $|a_i| \leq 10^9$

## 样例解释 1

数列变化如下：

- 第 $1$ 次操作后数列：$4,\ 3,\ 7,\ 5$
- 第 $2$ 次操作后数列：$4,\ 3,\ 7$
- 第 $3$ 次操作后数列：$11\ (4+7)$

## 样例解释 2

- 第 $1$ 次操作后数列：$100,\ 200\ (100+100)$
- 第 $2$ 次操作后数列：$200$

## 样例解释 3

- 第 $1$ 次操作后数列：$-4,\ 1,\ 2,\ 3$
- 第 $2$ 次操作后数列：$1,\ 2,\ 3$
- 第 $3$ 次操作后数列：$4$

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：[ARC092E] Both Sides Merger

- 作者：hyj0824（UID 117307）
- 发布时间：2023-08-05 17:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wkwc4aev

> 口胡错结论真是害人不浅

### 经典套路

如果我们给奇偶位置上的数分别染成黑白色，不难看出只有同种颜色才有可能合并，且在任意操作后该性质不变。问题就变成在奇数位或偶数位上选一些数使他们和最大。

开始以为奇偶分开，选的数必须连续，直接跑区间最大子段和。结果结论错了……事实上合并时可以跳过一些数不合并：

`1 0 -1 0 1`

如果跑最大子段和，那么答案是 $1$。而我们依次选第三个数、第二个数，最后答案是 $2$。所以奇偶分开，直接 $O(n)$ 只选正数求和即可，全是非正数就取最大值，顺便把选择的数的坐标存起来。

```cpp
// 下面以奇数为例：Jpos是选择的奇数的坐标
LL maxpos=1,SUM=0;
for(int i=1; i<=n; i+=2) {
	if(a[i]>0) SUM+=a[i],Jpos.push_back(i);
	if(a[maxpos] < a[i]) maxpos=i;
}
LL ANS1;
if(SUM) ANS1 = SUM;
else ANS1 = a[maxpos], Jpos.push_back(maxpos);
```

### 构造方案

逆着来操作，先把`n`到`pos.back()+1`删掉；

对于`pos`内部的相邻两个坐标 $l,r$ 取其中点坐标 $mid$，依次选择 $mid,mid-1,...,l+1$ 合并；

最后删`1`到`pos.front()-1`。

总复杂度 $O(n)$，具体细节看代码吧，欢迎 hack：


```cpp
#include <bits/stdc++.h>
using std::cin;
using std::cout;
using LL = long long;
using ull = unsigned long long;
using ld = long double;

const int maxn = 1010;

LL a[maxn];
int n;
std::vector<int> Jpos,Opos;

std::vector<int> ans;
void print(std::vector<int> &pos) {
	int i=n;
	while(i!=pos.back()) {
		ans.push_back(i),i--;
	}
	for(int p=pos.size()-1;p>=1;p--){
		int mid = (pos[p]+pos[p-1])>>1;
		int RE = pos[p]-mid;
		while(RE--) ans.push_back(mid--);
	}
	i = 1;
	while(i<pos.front()) {
		ans.push_back(1);
		i++;
	}
	cout << ans.size() << '\n';
	for(int j : ans){
		cout << j << '\n';
	}
}

int main() {
	std::ios::sync_with_stdio(0);

	cin >> n;
	for(int i=1; i<=n; i++) {
		cin >> a[i];
	}

	// ji
	LL maxpos=1,SUM=0;
	for(int i=1; i<=n; i+=2) {
		if(a[i]>0) SUM+=a[i],Jpos.push_back(i);
		if(a[maxpos] < a[i]) maxpos=i;
	}
	LL ANS1;
	if(SUM) ANS1 = SUM;
	else ANS1 = a[maxpos], Jpos.push_back(maxpos);

	maxpos=2,SUM=0;
	for(int i=2; i<=n; i+=2) {
		if(a[i]>0) SUM+=a[i],Opos.push_back(i);
		if(a[maxpos] < a[i]) maxpos=i;
	}
	LL ANS2;
	if(SUM) ANS2 = SUM;
	else ANS2 = a[maxpos], Opos.push_back(maxpos);

	cout << std::max(ANS1,ANS2) << '\n';
	if(ANS1==std::max(ANS1,ANS2)) {
		print(Jpos);
	} else {
		print(Opos);
	}
	return 0;
}
```

---

### 题解 2：题解：AT_arc092_c [ARC092E] Both Sides Merger

- 作者：zazic（UID 513937）
- 发布时间：2025-10-24 16:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/plz97q8f

## 前言

今天打模拟赛刚好出了这道题的改编题，赛场上想了个比较正确的结论，感觉证明比较显然因此直接码出来测大洋里，大洋里过了后就没管了，赛后打算具体证明一下，于是就有了这篇题解，代码改编自赛时代码，题解改编自模拟赛题目中我的题解，有一些我感觉可能对理解没有影响的部分我就跳过了，希望审核大大给过。

## 思考过程

这种题有一个非常显然的思路就是我们假设让哪一段区间成为最后一个数，我们规定这一段区间一定会成为最后一只数，容易发现只有长度为奇的区间才能合并成一只数（以下称为奇段），然后观察在这个区间内的合并过程，显然两个端点最终一定会被计入答案，然后说说我观察到的两个性质：

* 对于左端点而言的偶数位置一定不能被计入答案
* 对于左端点而言的奇数位置可以选择是否计入答案。

## 证明

证明性质 $1$：

假设左端点位置为 $l$，右端点位置为 $r$，合并的时候 $l$ 不改变，$r$ 减小。我们下面所指的 $l + n$ 均指该位置上的数。考虑位置 $l + 1$，想让 $l + 1$ 计入答案那么就需要 $l + 2$ 合并 $l + 1$ 和 $l + 3$，此时由于 $l + 1$ 被合并，$l + 2$ 成为了新的 $l + 1$，继续以上过程，最终 $l + 1 - r - 1$ 的数一定会被合并成 $1$ 个数，为什么不包含 $r$，因为 $l + 1 - r$ 是偶数段，最终一定会剩下 $r$。只剩下 $3$ 个数字，想让它们变成 $1$ 个，唯一的合并方法就是去掉 $l + 1$。对于除了 $l + 1$ 之外的偶数位，也可以通过合并操作转移到 $l + 1$ 上，因此性质 $1$ 得证。

证明性质 $2$：

*(1)首先我们显然可以构造一种情况（每次挑偶位作为被选中的点）使得所有奇数均被计入答案，那么考虑对下面的奇段数列进行观察：

$数值：1，1，1，1，1，1，1$。

$位置：1，2，3，4，5，6，7$。

由于偶数位置不可取，因此我们只关心奇数位置 $1，3，5，7$，并且我们先别管取值只关心位置，考虑能不能只计入 $1，5，7$ 的答案，而不计入 $3$ 的答案，由于我们只关心了奇数位置，所以 $1，5$ 中间一定是奇段，由最开始的定义可得奇段一定能被合并成一个数，那么显然该数列就变换为了：

$数值：1，1，1，1，1$。

$位置：1，2(2-4)，3(5)，4(6)，5(7)$。

其中括号里的数值代表原位置，那么根据*(1)那么显然可得 $1，5，7$ 被计入答案。因此对于一个奇位，想让它不被计入答案，可以通过将它所在的奇段合并成 $1$ 个数，而这个数一定在偶位上，又由于性质 $1$ 可知偶位不会被计入答案，因此性质 $2$ 得证。 

## 具体实现

思考到这里我们就能发现之前所想的——规定一个区间成为最后 $1$ 个数，这一部分显然有些多余，转化一下，由于答案越大越好，所以我们显然可以考虑整个数列奇数位上的正数或者偶数位（偶数位同理，就是选择的 $l$ 从偶数开始）上的正数，但正是由于我们的第一步假设，我们才能推出如此缤纷多彩的结论，这提醒我们一定要迈出第一步，**而且其实不会证也没关系，观察 + 模拟一下基本都能猜出来结论**，所以在今后大胆假设，积极模拟吧！

考虑如何构造方案：由于 $n$ 在本题比较小，直接模拟取数过程，即先删两端，另外的通过操作 $2$ 合并即可，时间复杂度 $O(n^2)$。

## 细节

注意样例中的全负情况以及最少操作数的处理，不过最少操作数没什么思维难度就不多讲了，稍微提一嘴 $1-l$ 和 $r-n$ 想要删掉不只能用操作 $1$ 还能用操作 $2$ 加速哟。

## Code:

赛时代码：

```
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define rep(i, a, b) for (int i = (a); i <= (b); ++i)
#define per(i, a, b) for (int i = (a); i >= (b); --i)
#define pii pair<int, int>
#define eb emplace_back
#define mk make_pair
#define ls x << 1
#define rs x << 1 | 1
#define in(name) freopen(name".in", "r", stdin);
#define out(name) freopen(name".out", "w", stdout);

const int N = 1005;
const ll inf = 1e18;
ll n, a[N];
ll b[N];
int pos[N], ops[N];
int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n;
    for (int i = 1;i <= n;i++) cin >> a[i];
    ll bestAll = -inf;
    int bestL = 1, bestR = 1, bestP = 1;
    for (int p = 1;p <= 2;p++) {
        int m = 0;
        for (int i = p;i <= n;i += 2) {
            ++m;
            b[m] = a[i];
            pos[m] = i;
        }
        if (m == 0) continue;
        ll curS = -inf;
        int tl = 1;
        for (int i = 1;i <= m;i++) {
            if (curS < 0) {
                curS = b[i];
                tl = i;
            }
            else curS += b[i];
            if (curS > bestAll || (p == 1 && bestAll == -inf && i == 1)) {
                bestAll = curS;
                bestL = pos[tl];
                bestR = pos[i];
                bestP = p;
            }
        }
    }
    cout << bestAll << "\n";
    int cur = n;
    int cnt = 0;
    int L = bestL;
    int R = bestR;
    for (int i = 1;i <= L - 1;i++) {
        ops[++cnt] = 1;
        cur--;
    }
    for (int i = 1;i <= n - R;i++) {
        ops[++cnt] = cur;
        cur--;
    }
    while (cur > 1) {
        ops[++cnt] = 2;
        cur -= 2;
    }
    cout << cnt << "\n";
    for (int i = 1;i <= cnt;i++) cout << ops[i] << "\n";
    return 0;
}
```

---

### 题解 3：ARC092E 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-07-16 19:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r3cohhb8

是 [CF1844C Particles](https://codeforces.com/problemset/problem/1844/C) 的原题。

Key observation：每个元素的下标奇偶性不改变。

于是讨论最后一个数是下标为奇数还是偶数加起来的数。将下标奇偶性相同的元素分开考虑。对于下标奇偶性相同的元素，不难发现答案的上界是所有 $> 0$ 的元素之和（没有 $> 0$ 的元素时选一个最大的），并且一定能够构造方案以达到上界。

例如，下面 `O` 代表对答案有贡献的元素，`.` 代表没有贡献的元素：

`.O.O...O`

方案是 `.O.O...O` $\to$ `O.O...O` $\to$ `O...O` $\to$ `O.O` $\to$ `O`。

因为 $n \le 10^3$，构造方案就直接模拟即可，复杂度 $O(n^2)$。

[code](https://atcoder.jp/contests/arc092/submissions/43670387)

---

### 题解 4：【题解】AT3944 [ARC092C] Both Sides Merger

- 作者：dd_d（UID 167999）
- 发布时间：2022-05-14 12:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/olqkb6c0

[更好的阅读体验](https://www.cnblogs.com/dd-d/p/16269670.html)  
### Sol  
首先，答案肯定是原序列的一个子序列之和。  
然后观察这个合并操作，很容易发现奇数位置只能与奇数位置合并，偶数位置只能与偶数位置合并。  
那么问题转化为要在奇数位置上选一些数或者偶数位置上选一些数使他们和最大。  
直接 dp 就行。  
构造方案的话先删两端的，然后每次取中点一个一个合并即可。  
时间复杂度 $O(n^2)$
### Code  
```cpp
//LYC_music yyds!
#include<bits/stdc++.h>
#define IOS ios::sync_with_stdio(0)
#define lowbit(x) (x&(-x))
#define int long long
using namespace std;
inline char gc()
{
	static char buf[1000000],*p1=buf,*p2=buf;
	return p1==p2&&(p2=(p1=buf)+fread(buf,1,1000000,stdin),p1==p2)?EOF:*p1++;
}
int read()
{
	int pos=1,num=0;
	char ch=getchar();
	while (!isdigit(ch))
	{
		if (ch=='-') pos=-1;
		ch=getchar();
	}
	while (isdigit(ch))
	{
		num=num*10+(int)(ch-'0');
		ch=getchar();
	}
	return pos*num;
}
void write(int x)
{
	if (x<0)
	{
		putchar('-');
		write(-x);
		return;
	}
	if (x>=10) write(x/10);
	putchar(x%10+'0');
}
void writesp(int x)
{
	write(x);
	putchar(' ');
}
void writeln(int x)
{
	write(x);
	putchar('\n');
}
const int N=5e3+10;
vector<int> G,Ans;
int n,a[N],dp[N],pre[N],ans,now,ff;
signed main()
{
//	freopen("1.in","r",stdin);
//	freopen("1.out","w",stdout);
	n=read();
	for (int i=1;i<=n;i++)
	{
		a[i]=read();
		if (a[i]>0) ff=1;
	}
	if (!ff)
	{
		int j=1;
		for (int i=1;i<=n;i++)
			if (a[i]>a[j]) j=i;
		writeln(a[j]); writeln(n-1);
		for (int i=1;i<j;i++)
			writeln(1);
		for (int i=n;i>j;i--)
			writeln(i-j+1);
		return 0;
	}
	for (int i=1;i<=n;i++)
	{
		dp[i]=a[i];
		for (int j=i-2;j>=1;j-=2)
			if (dp[j]+a[i]>dp[i]) dp[i]=dp[j]+a[i],pre[i]=j;
	}
	for (int i=1;i<=n;i++)
		if (ans<dp[i]) ans=dp[i],now=i;
	writeln(ans);
	while (pre[now])
	{
		G.push_back(now);
		now=pre[now];
	}
	G.push_back(now);
	reverse(G.begin(),G.end());
	for (int i=1;i<G[0];i++)
		Ans.emplace_back(1);
	int tot=G[0]-1;
	for (int i=n;i>=G[G.size()-1]+1;i--)
		Ans.emplace_back(i-tot);
	for (int i=0;i<(int)G.size()-1;i++)
	{
		int X=G[i+1]-G[i]+1-1;
		if (G[i+1]-G[i]==2)
		{
			Ans.emplace_back(2);
			continue;
		}
		for (int j=G[i]+1;j<G[i+1]-1;j+=2)
			Ans.emplace_back(3);
		Ans.emplace_back(2);
		tot+=X;
	}
	writeln(Ans.size());
	for (auto x:Ans)
		writeln(x);
}





```

---

### 题解 5：题解：AT_arc092_c [ARC092E] Both Sides Merger

- 作者：huizhuyan（UID 1863058）
- 发布时间：2026-11-12 09:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vdd6dxzs

# [ARC092E] Both Sides Merger

## 题目大意

给定一个长度为 $N$ 的整数序列 $a$，每次可以进行以下两种操作：

1. 选择数列两端的一个元素，将其删除。
2. 选择一个不在两端的元素，将它替换为左右两个相邻元素的和，同时删除左右两个相邻元素。

不断进行操作，直到数列长度变为 $1$。

求最终剩余元素的最大值，并输出一种达到最大值的操作方案。

## 思路分析

### 1. 关键性质

考虑第二种操作：

$$
[a_i,a_{i+1},a_{i+2}]\rightarrow[a_i+a_{i+2}]
$$

可以发现，被合并的两个元素在原数列中的下标相差 $2$，因此它们的奇偶性相同。

所以，最终剩下的元素一定是原数列中若干个奇数下标元素之和，或者若干个偶数下标元素之和。

反过来，只要选择的元素下标奇偶性相同，就可以通过操作将它们合并到一起。

因此，我们只需要分别考虑奇数下标和偶数下标。

### 2. 求最大值

假设最终保留奇数下标的元素。

为了使答案最大，显然应该保留所有正数，删除所有负数。零保留与否都不影响答案。

因此，奇数下标的最大贡献为：

$$
sum_1=\sum_{\substack{1\le i\le N\\i\bmod 2=1}}\max(0,a_i)
$$

同理，偶数下标的最大贡献为：

$$
sum_2=\sum_{\substack{1\le i\le N\\i\bmod 2=0}}\max(0,a_i)
$$

最终答案为：

$$
ans=\max(sum_1,sum_2)
$$

需要注意，如果所有元素都小于等于 $0$，那么两个贡献都为 $0$，但最终数列必须剩下一个元素。

这种情况下应该选择原数列中的最大元素。

### 3. 构造操作方案

求出最大值后，还需要构造操作序列。

先考虑存在正数的情况。

假设我们选择的是某一种奇偶性的所有正数，下标依次为：

$$
p_1,p_2,\ldots,p_k
$$

这些下标的奇偶性相同。

我们的目标就是保留这些元素，并将它们合并成一个元素。

**第一步：删除右侧无用元素。**

从数列末尾开始，不断删除最后一个元素，直到 $p_k$ 成为数列最后一个元素。

因此，依次输出：

$$
N,N-1,\ldots,p_k+1
$$

**第二步：删除左侧无用元素。**

不断删除数列第一个元素，直到 $p_1$ 成为数列第一个元素。

每次操作都选择位置 $1$。

**第三步：合并需要保留的元素。**

考虑两个相邻的目标元素：

$$
[A,x_1,x_2,\ldots,x_m,B]
$$

由于两个目标元素的原始下标奇偶性相同，因此它们之间有奇数个无用元素。

每次选择当前数列的第 $3$ 个元素，可以将它左右两侧的元素合并到该位置，同时删除左右两侧的元素。

重复操作，直到数列变成：

$$
[A,x,B]
$$

最后选择第 $2$ 个元素，就可以将 $A$ 和 $B$ 合并。

设两个目标元素的原始下标分别为 $p_i$ 和 $p_{i+1}$，那么需要：

$$
\frac{p_{i+1}-p_i-2}{2}
$$

次选择第 $3$ 个元素，再选择一次第 $2$ 个元素。

由于下标差为偶数，代码中使用：

$$
\frac{p_{i+1}-p_i-1}{2}
$$

次循环，两者在整数运算下相等。

处理完一对目标元素后，合并结果会留在原来左侧目标元素的位置，因此可以继续处理下一对目标元素。

如果所有元素都小于等于 $0$，则只需要保留最大元素，先删除它右侧的元素，再删除它左侧的元素即可。

## 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int INF=0x3f3f3f3f3f3f3f3f;
const int N=1100;

int n,a[N],sum[2];
vector<int> pos,ans;

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);cout.tie(nullptr);
    cin>>n;
    for(int i=1;i<=n;++i) {
        cin>>a[i];
        if(a[i]>0) sum[i&1]+=a[i];
    }
    if(max(sum[0],sum[1])==0) {
        int p=max_element(a+1,a+n+1)-a;
        cout<<a[p]<<"\n"<<n-1<<"\n";
        for(int i=n;i>p;--i) cout<<i<<"\n";
        for(int i=p-1;i>=1;--i) cout<<"1\n";
        return 0;
    }
    int op=(sum[1]>=sum[0]);
    for(int i=1;i<=n;++i)
        if((i&1)==op&&a[i]>0)
            pos.push_back(i);
    for(int i=n;i>pos.back();--i) ans.push_back(i);
    for(int i=1;i<pos.front();++i) ans.push_back(1);
    for(int i=0;i+1<(int)pos.size();++i) {
        for(int j=0;j<(pos[i+1]-pos[i]-1)/2;++j)
            ans.push_back(3);
        ans.push_back(2);
    }
    cout<<sum[op]<<"\n"<<ans.size()<<"\n";
    for(int v:ans) cout<<v<<"\n";
    return 0;
}
```

---

### 题解 6：AT_arc092_c [ARC092E] Both Sides Merger

- 作者：_JF_（UID 361141）
- 发布时间：2024-09-14 14:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rzn12ntp

模拟赛出了这题的改编版本，差点场切，但挂 $5$。

写一下自己的思考过程。

[[ARC092E] Both Sides Merger ](https://www.luogu.com.cn/problem/AT_arc092_c)

首先我们关注到一个事实，如果我们从当前的 $i$ 开始进行合并的话，合并一定能从左到右进行。

因为发现，考虑 $[i,j]$，如果我按 $[k,j]$，$[i,k-1]$ 顺序合并，和 $[i,k-1]$，$[k,j]$ 是等价的，就都是获得两个区间的贡献。

注意到在这里删除操作不会造成影响。

继续考察，我们发现对于一个位置 $i$，如果想要合并，那么中间至少要间隔奇个位置，且间隔完了的下一个位置 $j$ 必须满足 $a_j\ge 0$，才有合并意义。

然后我们就可以得到，合并的方式只有两种，从 $1$ 位置开始合并；或者从 $2$ 位置开始合并（也就是分奇偶），你注意到你开始的位置越左，你的答案一定不劣。

于是我们就在 $O(n)$ 求到了最值。

方案的话，直接模拟我们取的过程即可。

---

