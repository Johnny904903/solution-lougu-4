# AT_arc225_d [ARC225D] Gap Swap (easy)

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc225_d

## 题目描述

**本题的设定与 Problem E 相似，但操作的代价不同。**

给定一个 $P$ 的排列，$P$ 是 $ (1,2,\ldots,N) $ 的一个全排列。你可以对 $P$ 执行以下操作：

- 选择整数 $i$ 和 $j$，满足 $1 \le i < j \le N$。此时，要求对于所有满足 $i < k < j$ 的整数 $k$，都有 $P_k = k$。然后交换 $P_i$ 和 $P_j$。
  该操作的**代价是 $\boldsymbol{j-i}$**。

注意，如果 $i+1 = j$，则不存在满足 $i < k < j$ 的整数 $k$，因此这种情况下操作总是可以执行。所以，总是存在一种操作序列能将 $P$ 排序为递增序列。

请你求出将 $P$ 排序为递增序列所需的最小总代价。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$  $P_1$  $P_2$  $\ldots$  $P_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
6
6 2 3 5 4 1
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
3
1 2 3
```

### 样例输出 #2

```text
0
```

## 提示

### 样例解释 1

例如，可以通过以下两个操作将 $P$ 排序为递增序列，总代价为 $6$。

- 第一次操作：选择 $i=4, j=5$，交换 $P_4$ 和 $P_5$。代价为 $1$。
- 第二次操作：选择 $i=1, j=6$，交换 $P_1$ 和 $P_6$。代价为 $5$。

无法用小于 $6$ 的代价将 $P$ 排序，因此答案为 $6$。

### 样例解释 2

所需总代价可以为 $0$。

### 约束条件

- $2 \le N \le 5\times 10^5$
- $1 \le P_i \le N$
- $P$ 是 $ (1,2,\ldots,N) $ 的一个全排列。
- 输入的所有数均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc225_d [ARC225D] Gap Swap (easy)

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-07-24 18:57
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/dfudw8ca

史上最搞笑 arc D 没有之一，了吧。不期待未来 AtCoder 在这方面再创新高。

---

你发现如果一个序列没有被排序完成那么一定有至少一个元素需要前移，至少一个元素需要后移，而且这两个点需要前移的在需要后移的后面，并且交换后不会有点跑过头超过预期位置，也就是方向保持不变或者到达目标位置。

啊，如果你要问我这个怎么做到呢，你考虑把已经归位的不看，然后对剩下的做冒泡。这个显然是一个合适的构造。

然后做完了，这意味着每个点独立来看都是可以无损的一步一步走回自己的位置的，总移动步数就是每个点距离自己原位置的距离，因为一步操作可以同时完成正负移动相同的距离，所以只统计一个方向的距离就好了。

时间复杂度线性。

```cpp
inline void solve(){
    int n;
    cin>>n;
    int ans=0;
    for(int i=1;i<=n;i++){
        int x;
        cin>>x;
        ans+=max(x-i,0ll);
    }
    cout<<ans<<'\n';
}
//「如你所见，昨天可是很辛苦呢。」
// 我说。

// 真的非常辛苦。毕竟发生了这种事跟那种事呢。
```

---

### 题解 2：题解：AT_arc225_d [ARC225D] Gap Swap (easy)

- 作者：违规用户名968688（UID 968688）
- 发布时间：2026-11-17 15:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a4tjgjb0

### 前言

何题目？

### 题解

先说结论，答案为 $\frac{\sum{|p_i-i|}}{2}$，接下来考虑这个数是怎么来的。

首先，对于一个数，如果其 $p_i = i$，我们肯定不管它，然后，我们考虑对于位置为 $p_i$，那么我们肯定要将 $p_i$ 移动到 $i$。

同时，因为支持相邻交换，所以显然不会出现 $p_i>i$ 时会出现走到 $p_i<i$ 的情况，$p_i < i$ 同理，这种情况显然不优，所以答案就是上述所说的式子。

### 代码

~~好久没有写过这么简单的代码了~~

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
signed main()
{
	int n;
	int ans = 0;
	scanf("%lld",&n);
	for(int i=1;i<=n;i++)
	{
		int x;
		scanf("%lld",&x);
		ans += max(x-i,0ll);
	}
	printf("%lld\n",ans);
}
```

---

### 题解 3：题解：AT_arc225_d [ARC225D] Gap Swap (easy)

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-31 16:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ymiz14x5

## Solution

已经满足 $p_i=i$ 的不可能被换，想象这些东西已经被删掉了。因此相当于没有了中间的 $p_k=k$ 的限制。

由于剩下的元素不是有序的，所以一定会出现逆序对，我们花费 $|p_i-p_j|$ 的代价将一对逆序对 $(i,j)$ 换成正序对，直到没有逆序对为止。

因此答案为 $\frac{\sum|i-p_i|}{2}$。

代码不放了。

---

### 题解 4：题解：AT_arc225_d [ARC225D] Gap Swap (easy)

- 作者：Null_Set（UID 2045541）
- 发布时间：2026-07-29 11:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xw8wvdu8

前言：本蒟蒻的第 $8$ 篇题解，求过。

## 题意

自己看 [题目传送门](https://www.luogu.com.cn/problem/AT_arc225_d)。

## 思路

剧透结论：答案等于：

$$
\frac{\sum_{i=1}^{N}|i-P_i|}{2}
$$

:::success[简证]{open}
令 $pos_x$ 为数值 $x$ 当前所在的位置。

数 $x$ 要移动到目标位置 $x$，至少需要移动 $|pos_x - x|$ 步。

所有数至少需要移动的总步数为：

$$
S = \sum_{x=1}^N |pos[x] - x|
$$

设 $a$ 为本次交换的代价，则一次交换会让两个数各自移动 $a$ 步，所以总步数增加了 $2a$ 步，因此代价为总步数的一半。

所以最小代价为 $S / 2$，且下界可以通过合适的交换顺序达到。
:::

## 代码

仅有 $18$ 行的代码！

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+50;//数组要开够
int n,pos[N];
long long sum;//统计总步数
int main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		int x;
		cin>>x;
		pos[x]=i;//记录 x 的下标
	}
	for(int i=1;i<=n;i++){
		sum+=abs(pos[i]-i);//统计这个数需要移动几步
	}
	cout<<sum/2;//根据证明可得
	return 0;
}
```

## AI 使用说明

**本文在完稿后使用 DeepSeek 进行格式的检查和语句的润色。**

---

### 题解 5：题解：AT_arc225_d [ARC225D] Gap Swap (easy)

- 作者：yedalong（UID 1237680）
- 发布时间：2026-07-25 19:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fis290da

答案是 $\frac12\sum{|P_i-i|}$，很好猜得出来，凭直觉也很正确，这里带来个稍微严谨点的证明。

首先，我们只要保证对于每次交换我们选择 $i$ 和 $j$ 满足 $i<j\land P_i>i\land P_j<j$，就会发现每次交换就会有两个元素离目的地挨得更近些，并且代价刚刚好就是它移动的距离，而一次能移动两个元素，答案为 $\frac12\sum{|P_i-i|}$ 是显然的。

现在需要证明每一次都能选出合法的 $i$ 和 $j$。我们将归位的元素都排除后，剩下的序列 $a_1,a_2,\dots,a_m$，这时候我们注意到 $P_{a_1}>a_1,P_{a_m}<a_m$，这样的话中间一定会出现个 $P_{a_i}>a_i$ 且 $P_{a_{i+1}}<a_{i+1}$，这个也是显然地，所以每一次的操作都能满足最优的要求。

:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
int n,x;
long long ans;
int main(){
	cin>>n;
	for(int i = 1;i<=n;i++)
		cin>>x,ans+=abs(x-i);
	cout<<ans/2;
	return 0;
}

---

### 题解 6：题解：AT_arc225_d [ARC225D] Gap Swap (easy)

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-07-23 15:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/iml4aiwx

先说结论，答案等于：

$$
\frac{\sum_{i=1}^n |i - p_i|}{2}
$$

下面定义有效交换为对数对 $(i,j),i<j$ 满足 $p_i > i,p_j < j$，且 $\forall k \in (i,j),p_k = k$ 的交换操作。

下面定义一个数 $p_i$ 的「归宿」为位置 $p_i$，即这个数最终处于的位置。

如果数列非有序时任意有效交换一定存在，那么不断进行有效交换，每个数 $p_i$ 都会趋近于自己的「归宿」，且总路程恰等于 $|i-p_i|$。

下面证明有效交换一定存在。

假设不存在有效交换，说明不存在数对 $(i,i+1)$ 满足 $p_i > i,p_{i+1}<i+1$，即不存在数对满足 $p_i > p_{i+1}$，说明数列有序，与数列非有序矛盾。

代码不放了。

欢迎找错，欢迎 hack。

---

### 题解 7：题解:AT_arc225_d

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-07-20 23:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gaeckz3e

:::warning[闲话]
这道题虽然比第三题简单，但是对于做出第五题来说至关重要。
:::

:::info[题目信息]
算法：排序，构造

kenkooo难度：$1534$

通过人数：$782$ / $1552$
:::

:::success[Hint1]
本题代码十三行。
:::

:::success[Hint2]
对比这道题与下一道题的代价的区别，总结一下这道题代价的性质。
:::

:::success[Hint3]
发现由于 $(a-b)+(b-c)=(a-c)$，所以从 $i$ 移动到 $j$ 需要 $|i-j|$ 的代价。
:::

:::success[Hint4]
发现一个数到达指定位置后就不对后续操作造成影响了，可以去掉。
:::

:::success[Hint5]
思考答案与所有数的位移大小之和的关系。
:::

:::success[题解（Easy）]
我们发现，我们每次可以交换相邻的两个位移方向相反的数，所以说一次操作可以使位移之和减少 $2$，所以答案就是位移之和除以二。
:::

:::info[代码（Easy）]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int a[500010],sum;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int n; cin>>n;
	for (int i=1; i<=n; i++){
		int x; cin>>x; sum+=abs(x-i);
	}
	cout<<sum/2<<"\n"; 
} 
```
:::

:::error[常见错误]
不要忘记开 long long。
:::

---

### 题解 8：题解：AT_arc225_d [ARC225D] Gap Swap (easy)

- 作者：Hhy140516（UID 1176359）
- 发布时间：2026-10-21 11:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gddktxmz

[题目传送门](https://www.luogu.com.cn/problem/AT_arc225_d)

# 分析

诈骗题。

可以考虑，只要把已经归位的点都删掉，那么就变成了交换连续的点。

可以发现，一个在 $p_x$ 的 $x$，至少要，移动 $|p_x-x|$ 步。但会重复，因为一个点在移动的时候，其他点也会移动，所以答案要除二。

---

### 题解 9：题解：AT_arc225_d [ARC225D] Gap Swap (easy)

- 作者：dvsfanjo（UID 1198462）
- 发布时间：2026-09-01 17:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wqeho0wt

## 思路

相当于去掉 $p_i=i$ 后的逆序对，然后冒泡过去到对应的位置，每个位置造成的贡献是 $\frac{|p_i-i|}{2}$ 而总贡献为每个位置贡献之和。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 5e5 + 5;
int n, a[maxn], ans; 
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
		ans += abs(i - a[i]);
	}
	ans >>= 1;
	cout << ans << '\n';
	return 0;
}

```

---

### 题解 10：题解：AT_arc225_d [ARC225D] Gap Swap (easy)

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2026-07-22 17:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3b4zt3aa

这道题的答案其实就是 $\frac 12\sum|P_i-i|$。

##### Part-1 先证下界
定义势能 $E=\sum|P_i-i|$。

引理：$|a-c|+|b-d|-|a-d|-|b-c|\le 2|c-d|$。
>	令 $x=a-c$，令 $y=b-d$，令 $z=c-d$。
>
>	原命题转化为 $|x|+|y|-|x+z|-|y-z|\le 2|z|$。
>
>	由三角形不等式：
>
>	$$|x+z|\ge|x|-|z| \Rightarrow -|x+z|\le|z|-|x|\\|y-z|\ge|y|-|z| \Rightarrow -|y-z|\le|z|-|y|$$
>	故 $|x|+|y|-|x+z|-|y-z|\le|x|+|y|+|z|-|x|+|z|-|y|=2|z|$。
>
>	证毕。

由引理可得，耗费 $|i-j|$ 代价，交换 $i$ 和 $j$ 降低的势能:
$$
\begin{aligned}
\Delta E&=|P_i-i|+|P_j-j|-|P_i-j|-|P_j-i|\\
&\le 2|i-j|
\end{aligned}
$$

故最少操作代价的值最小为 $\frac 12\sum|P_i-i|$。

##### Part-2 构造方案
设 $S=\{i|P_i\neq i\}$，排序后从 $1$ 标号到 $m=|S|$。

对于任意 $i\le S_1$，都有 $P_i=i$，故 $P_{S_1}>S_1$，同理 $P_{S_m}<S_m$。

故存在相邻的 $x=y-1$，满足 $P_{S_x}>S_x$ 且 $P_{S_y}<S_y$。

令 $i=S_x$，令 $j=S_y$，则交换 $i$ 和 $j$ 前，$P_i>i$ 且 $P_j<j$。

因为对于任意 $i\le k\le j$，都有 $P_k=k$，故 $P_i\ge j$ 且 $P_j\le i$。

$$
\begin{aligned}
\Delta E&=|P_i-i|+|P_j-j|-|P_i-j|-|P_j-i|\\
&=P_i-i+j-P_j-(P_i-j)-(i-P_j)\\
&=2(j-i)
\end{aligned}
$$

而当 $m\ge 2$ 时始终能操作，$m=1$ 的情况不存在，$m=0$ 时已经还原，故这种方案是可行的，且耗费代价最小。

代码太简单，不放了。

---

### 题解 11：arc225d 题解

- 作者：anke2017（UID 1076971）
- 发布时间：2026-07-19 22:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wlbtmtdf

注意到价格为 $|j-i|$，这意味着一个数 $i$ 如果一开始在位置 $p_i$，回到它应有的位置至少要 $|p_i-i|$ 代价。当然，这些操作可以同时让两个数回到位置，故答案下限为 $\sum_{i=1}^n|p_i-i|$。其中 $p_i$ 表示 $i$ 在原排列的位置。

我们可以证明这是可以取得的：

只要当前序列不是有序的，就一定可以找到一个逆序对。我们先去掉序列中已经归位的数，再找相邻的逆序对 $(i,j)$，设它们是 $p_i,p_j$，这时候，交换它们显然会让它们都更接近自己原来的位置，于是我们用 $|p_i-p_j|$ 的代价让它们离自己的位置总共更接近了 $2|p_i-p_j|$。不断调整即可取得上述值。于是命题得证。

闲话：作者数组开小，吃了这场比赛中唯一的一发罚时。

:::success[[代码](https://atcoder.jp/contests/arc225/submissions/77676696)]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int a[501010];
signed main(){
	ios::sync_with_stdio(false);cin.tie(0);
	int n;cin>>n;
	for(int i=1;i<=n;i++){
		int x;cin>>x;
		a[x]=i;
	}
	int ans=0;
	for(int i=1;i<=n;i++)ans+=abs(a[i]-i);
	cout<<ans/2<<'\n';
	return 0;
}
//为什么看起来有些像 (\sum_{i=1}^n |p_i-i|)/2
//构造方法显然（只要不断找到两个不浪费操作的数并移动就好了？）
//好吧答案不大于它才是显然的
//构造呢？
//只要当前序列不有序就可以找到一个逆序对，这时候让它们尽量靠拢就好了
//所以就这样了？
//反正最后没做出来不吃罚时
//坏了这下吃了
```
:::

---

### 题解 12：题解：【ARC225】D - Gap Swap (easy)

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-07-21 15:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wwfsr3qc

# 题解：ARC225 - D

题面：[Gap Swap (easy)](https://atcoder.jp/contests/arc225/tasks/arc225_d)。

## 解题思路

对任意两个值 $i, j$ 进行交换，总移动距离为 $2 \times (j - i)$，实际代价为 $j - i$。

而显然，由于序列的值保证为 $1 \sim N$，所以最终状态肯定为 $\{ 1, 2, 3, \dots, N \}$，每个元素 $i$ 只需要从 $P_i$ 移动到 $i$ 即可，所以代价为 $|i - P_i| \div 2$。

因此答案即为 $\sum_{i = 1}^{n} |i - P_i| \div 2$。

### 正确性证明

首先，以上答案是取值的下界，这个值取到时当且仅当 $i$ 位置的元素始终是向 $P_i$ 移动的。

令当前状态位置最靠前的未归位的值是 $P_j$，此时位于位置 $i$，显然 $P_j > i$，要向后移动，而位置 $P_j$ 上的元素重复此推断，显然最终会落脚到 $k > P_k$ 这样一个状态上。而每次判断都必定有这种情况，因此可以保证对任意 $i$ 有 $i$ 位置的元素始终是向 $P_i$ 移动。

## 代码实现

```cpp line-numbers
#include <iostream>
#include <vector>
#include <algorithm>
#include <array>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    int n; cin >> n;
    vector<int> p(n + 1);
    ll sum = 0;
    for (int i = 1; i <= n; i++) {
        cin >> p[i];
        sum += abs(i - p[i]);
    }
    cout << sum / 2 << endl;
    return 0;
}
```

---

