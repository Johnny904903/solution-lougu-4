# AT_arc214_c [ARC214C] Divide into 4 Teams

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 背包 DP, 组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc214_c

## 题目描述

有 $N$ 个人，编号为 $1, 2, \dots, N$。第 $i$ 个人的**力量值**为 $P_i$。

现在要将每个人分配到 $A, B, C, D$ 四支队伍中的一支中，组成四支队伍。共有 $4^N$ 种分法；在这些分法中，求满足下列所有条件的方案数，对 $998244353$ 取模后输出：

- 每个队伍 $A, B, C, D$ 至少有一人。
- $A$ 队所有人的力量值之和等于 $B$ 队所有人的力量值之和。
- $C$ 队所有人的力量值之和等于 $D$ 队所有人的力量值之和。

## 输入格式

输入按如下格式从标准输入给出：

> $N\ P_1\ P_2\ \ldots\ P_N$

## 输出格式

输出满足题意条件的方案数，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
4
1 1 2 2
```

### 样例输出 #1

```text
8
```

### 样例输入 #2

```text
9
1 2 3 4 5 6 7 8 9
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
24
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
```

### 样例输出 #3

```text
289359125
```

## 提示

### 样例解释 1

下列八种分组方式满足条件：

| 人员1 | 人员2 | 人员3 | 人员4 | 分组方式1 | ABCD |  
|---|---|---|---|---|---|  
| 人员1 | 人员2 | 人员3 | 人员4 | 分组方式2 | BACD |  
| 人员1 | 人员2 | 人员3 | 人员4 | 分组方式3 | ABDC |  
| 人员1 | 人员2 | 人员3 | 人员4 | 分组方式4 | BADC |  
| 人员1 | 人员2 | 人员3 | 人员4 | 分组方式5 | CDAB |  
| 人员1 | 人员2 | 人员3 | 人员4 | 分组方式6 | CDBA |  
| 人员1 | 人员2 | 人员3 | 人员4 | 分组方式7 | DCAB |  
| 人员1 | 人员2 | 人员3 | 人员4 | 分组方式8 | DCBA |  

### 样例解释 2

没有分组方式满足条件。

### 数据范围

- $4 \leq N \leq 500$
- $1 \leq P_i$
- $\sum_{1 \leq i \leq N} P_i \leq 10^5$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc214_c [ARC214C] Divide into 4 Teams

- 作者：ran_qwq（UID 743048）
- 发布时间：2026-02-10 16:41
- 点赞：27
- 原文链接：https://www.luogu.com.cn/article/j0fwnxc9

结论：设 $S$ 为和为 $\sum P_i$ 的一半的子集数量，答案为 $S^2-2S$。

令集合 $X=A\cup C$，$Y=B\cup C$。转化为选择 $X,Y$，要求 $C=X\cap Y$、$A=X-Y$、$B=Y-X$、$D=U-X-Y$ 均非空且 $X,Y$ 的和均为 $\sum P_i$ 的一半。

考虑总方案数减去不合法方案数。总方案数是 $S^2$，其中 $S$ 可以用背包 dp $O(n\sum P_i)$ 求出。对于一个 $X$，有且仅有 $Y=X$ 和 $Y=U-X$ 这两种情况是不合法的。所以答案是 $S^2-2S$。

[这是代码。](https://atcoder.jp/contests/arc214/submissions/73180054)

---

### 题解 2：题解：AT_arc214_c [ARC214C] Divide into 4 Teams / [SNOW] - 41

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-02-10 12:13
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/rarzssp3

过程全错结果全对这一块 /lh

下面是赛时思路。

---

考虑把 $AC$ 捆绑，$BD$ 捆绑。

显然这两个包大小相同，且大小为总和的一半。

如果总和是奇数那么显然无法划分。

我们可以用背包状物求出划分一半的方案数 $c$。

然后划分 $AC$ 有 $c$ 种方案，划分 $BD$ 有 $c$ 种方案，于是答案就是 $c^2$！

做完啦。

接下来只要求两个方案中相同的切分方案就好咯……

---

……什么鬼啊。

上面的做法疯了不用管它。

显然确定了 $AC$ 的 $c$ 以后 $BD$ 的会随之确定，然后后面的切分方案是不好做的。

如果按照上面的做法，$AC$ 和 $BD$ 的集合会选中重复的点……

诶，重复的点的大小和没选中的点大小刚好相等诶，这样刚好可以有 $4$ 组。

那不是做完了吗！直接 $c^2$，不需要考虑后面求切分方案的事情了。

---

:::info[诶挂了。]
没过样例。偏大。怎么会这样。

样例三这么大怎么看啊。来样例一找找规律。

要除二吗？没过样例三。

刚好差 $2c$，那我减去呢？诶？过样例了？

诶，过了？？？？
:::

为什么会偏大？

你不能有队伍是空的啊，显然当两个集合完全相同或者完全不交的时候只能区分两个队伍。

于是其实是对于每一个 $c$ 有 $c-2$ 个合法选择。

答案即为 $c(c-2)$。

```cpp
#include<bits/stdc++.h>
#define lowbit(x) x&(-x)
#define mod 998244353
#define int long long
#define inf 1000000000000000000
using namespace std;
int a[505];
int dp[100005];
void solve(){
    int n;
    cin>>n;
    int sum=0;
    for(int i=1;i<=n;i++)
    cin>>a[i],sum+=a[i];
    if(sum&1){
        cout<<0;
        return;
    }
    sum/=2;
    dp[0]=1;
    for(int i=1;i<=n;i++)
    for(int j=sum;j>=a[i];j--)
    dp[j]+=dp[j-a[i]],dp[j]%=mod;
    cout<<(dp[sum]*dp[sum]%mod-2*dp[sum]%mod+mod)%mod<<'\n';
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
//「……这样只有我的份而已，对不对？」

//「什么意思？」

//「那个……我希望能连妹妹的衣服一起买。」

//「…………」

// 我轻轻摸了摸爱丽洁的头。
//「只要你喜欢，不管是什么衣服，要多少件都可以。」

// 手上传来粗糙布料及角的触感，她就眯起眼「耶～」一声欢呼展露笑颜。
```

rp 花在了奇怪的地方……

---

### 题解 3：题解：AT_arc214_c [ARC214C] Divide into 4 Teams

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2026-02-10 18:43
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/wpw0n3f1

闲话：当你在场上推了一大堆依然不会，等题解出来后 be like：
![](https://cdn.luogu.com.cn/upload/image_hosting/cz2oj1dq.png)

由于本题直接 DP 计数并非可做，于是我们考虑推一点组合意义性质。事实上，我们唯一可以轻松求出的便是将其分成 $(A+C,B+D)$ 的方案数（以下记为 $X$），这个就是平凡的背包 DP 计数。我们大胆猜想答案与这个直接相关。我们发现对于任意两种划分方案，从调整的角度看，都可以认为处于两者同为左部的物品集合为 $A$，同为右部物品集合为 $C$，置换的对应为 $B$ 和 $D$。注意到 $(A,B,C,D)$ 有序四元组和划分方案有序对的置换是一一对应的（但需排除两种划分方案不交的 $X$ 种情形），于是简单组合数即可知方案数是 $X^2-2X$ 的。代码不必放了吧。

---

### 题解 4：ARC214C

- 作者：Register_int（UID 406941）
- 发布时间：2026-02-08 21:49
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/t0opyx6j

咋敢出的这种弱智题。

不难发现条件等价于 $A+C=B+D$ 且 $A+D=B+C$。因此假设你求出了划分为 $A,B$ 且 $A=B$ 的方案数 $x$，你可以把两个这样的方案搓一起构造出来划分为 $A,B,C,D$ 的方案。

但是有个小问题，就是两个方案不能本质相同，所以要扣掉两个，答案为 $x(x-2)$。$x$ 用背包算即可，时间复杂度 $\mathcal{O}(nV)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 5e2 + 10;
const int MAXM = 1e5 + 10;
const int mod = 998244353;

int n, m, a[MAXN], dp[MAXM];

int main() {
	scanf("%d", &n), *dp = 1;
	for (int i = 1; i <= n; i++) {
		scanf("%d", &a[i]);
		for (int j = m; ~j; j--) {
			dp[j + a[i]] += dp[j];
			dp[j + a[i]] < mod || (dp[j + a[i]] -= mod);
		}
		m += a[i];
	}
	if (m & 1) return puts("0"), 0;
	int x = dp[m >> 1];
	int ans = (ll)x * (x - 2 + mod) % mod;
	printf("%d", ans);
}
```

---

### 题解 5：ARC214C 题解

- 作者：lbmzxhb（UID 688191）
- 发布时间：2026-02-09 08:33
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/b7z846pk

感觉这题根本观察不出来结论啊。给一种根本不用任何观察的方法。

### 思路：

首先把至少有一个的限制去掉，显然只要算出来去掉限制的方案数减去分到两组的方案数就是答案。

然后考虑一个比较显然的组合意义：

- 维护一个平面上的点 $(x,y)$，初始在原点，对于第 $i$ 个数，可以将点 $(x,y)$ 上下左右移动 $P_i$ 个单位长度，求 $n$ 个数都做完操作之后 $(x,y)$ 回到原点的方案数。

这东西显然可以生成函数：

$$
\begin{aligned}
&[x^{0}y^{0}]\prod_{i=1}^n (x^{-P_i}+y^{-P_i}+x^{P_i}+y^{P_i})\\
=&[x^{0}y^{0}]\prod_{i=1}^n (1+x^{-P_i}y^{-P_i})(x^{P_i}+y^{P_i})\\
&=[x^{0}y^{0}]\left(\prod_{i=1}^n (1+x^{-P_i}y^{-P_i})\right)\left(\prod_{i=1}^{n}(x^{P_i}+y^{P_i})\right)
\end{aligned}
$$

然后左右两坨东西的乘积就可以用 $dp$ 算了。时间复杂度 $\mathcal O(n\sum_{i=1}^{n}P_i)$。

然后这个东西还可以证明官方题解中 $X^2-2X$ 的结论，证明如下：

:::success[证明]
以下令 $S=\sum_{i=1}^n P_i$。

观察一下左右两坨东西，能发现左边那坨最终每一项的 $x$ 和 $y$ 的指数都相等，右边那坨最终每一项的 $x$ 和 $y$ 的指数之和都是 $S$。而最终要求常数项的系数，这也就要求左右两边的 $x,y$ 指数相加都等于 $0$。

具体地，设左边算出来后的 $x^ay^a$ 与右边算出来后的 $x^{-a}y^{-a}$ 乘起来得到常数项系数。则有 $(-a)+(-a)=S$，解得 $a=-\frac{S}{2}$。那么，只需要知道左边 $x^{-\frac{S}{2}}y^{-\frac{S}{2}}$ 项系数与右边 $x^{\frac{S}{2}}y^{\frac{S}{2}}$ 项系数即可。左边相当于一个数要么不选要么选，最终选的数的和等于 $\frac{S}{2}$ 的方案数；右边相当于一个数要么选 $A$ 要么选 $B$，最终 $A,B$ 的和都等于 $\frac{S}{2}$ 的方案数，显然左右等价。假设其中一个的答案等于 $X$，那么上面的式子答案就是 $X^2$。最后还要减掉其中有空集的方案数，等于 $2X$，最终答案等于 $X^2-2X$。
:::

[提交链接](https://atcoder.jp/contests/arc214/submissions/73137419)。

---

### 题解 6：ARC214C

- 作者：Expert_Dream（UID 768530）
- 发布时间：2026-02-09 08:40
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/orqnhob0

首先，发现 Dp 非常难搞，可以得到一个 $O(n V^2)$ 的 Dp，但是发现很难优化，考虑组合意义。首先，如果 $\sum P$ 为奇数，方案 $0$。那么我们设 $X$ 代表一个集合 $U = \{1,2,\dots,n\}$ 的一个子集满足 $\sum\limits_{i\in U} P_i = \frac{\sum P}{2}$ 的方案数。那么 $X$ 是很容易通过 Dp 求解的，时间复杂度是 $O(nV)$。那么我们考虑如何将 $X$ 算成答案。首先，设四个团队的集合分别为 $A$，$B$，$C$，$D$，那么题目是 $\sum A = \sum B$，$\sum C = \sum D$，于是有 $\sum A + \sum C = \frac{\sum P}{2}$ 和 $\sum B + \sum D = \frac{\sum P}{2}$。所以集合 $A \cup B \cup C$ 如果被选定，那么 $D$ 就是剩下的，也就满足了，所以转换成了考虑 $A \cup B \cup C$ 且满足 $\sum A + \sum C = \frac{\sum P}{2}$ 的方案数，又因为 $\sum A = \sum B$，所以 $\sum C \cup B = \sum A \cup C = \frac{\sum P}{2}$。那么再次转化成了求两个 $\sum = \frac{P}{2}$ 的集合满足交集非空，且对称差集非空。那么所有的方案数就是 $X^2$ 再减去 $X$ 个空交集和 $X$ 个空对称差集的方案。于是答案就是 $X^2 - 2X$。

---

### 题解 7：题解：AT_arc214_c [ARC214C] Divide into 4 Teams

- 作者：Aurie（UID 999244）
- 发布时间：2026-02-10 08:15
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ahgog1ae

## 思路

先不考虑非空的限制，要求 $A=B$ 且 $C=D$ 将其转化为 $A+C=B+D$ 且 $A+D=B+C$，这两个条件显然是充要的。

画一个图：

| A | D |
|:-:|:-:|
| **C** | **B** |

此时要求行之和相等，列之和相等。可以发现行之间无论如何分配都不影响列之间的分配，行列之间相互独立，此时不妨把两行看成两个盒子，两列看成两个盒子，分别计算，再用乘法原理合并。

可以做一个 DP 算出将物品分成两组且两组相等的方案数，记其为 $x$，则上述问题的方案数就是 $x^2$。

最后减去存在一个空的方案数，这一方案数显然是 $2x$，因此答案为 $x^2-2x$。

::::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;
constexpr int V = 1e5 + 10, mod = 998244353;
void solve() {
	int n;
	cin >> n;
	vector<int> dp(V), a(n + 1);
	int sum = 0;
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
		sum += a[i];
	}
	if (sum & 1) {
		cout << 0 << endl;
		return;
	}
	dp[0] = 1;
	for (int i = 1; i <= n; i++) {
		for (int j = sum; j >= a[i]; j--) {
			(dp[j] += dp[j - a[i]]) %= mod;
		}
	}
	int ans = (long long) dp[sum >> 1] * dp[sum >> 1] % mod;
	(ans -= dp[sum >> 1] * 2 % mod) %= mod;
	ans += mod;
	ans %= mod;
	cout << ans << endl;
}
int main() {
	int t;
//	cin >> t;
	t = 1;
	while (t--) solve();
	return 0;
} 
```

::::

---

### 题解 8：题解：AT_arc214_c [ARC214C] Divide into 4 Teams

- 作者：Lcm_simida（UID 1077535）
- 发布时间：2026-02-10 18:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qr1xdbw8

神秘题，场上想了一个小时没想出来。

令 $m$ 为能力的总和，则 $m$ 必然为偶数，否则就无解。

考虑 $dp_{i,j}$ 表示取前 $i$ 个人，能力和为 $j$ 的集合的方案数，转移为 $dp_{i,j}=dp_{i-1,j}+dp_{i-1,j-p_i}$。

之后我们考虑独立地选两个总和均为 $\frac{m}{2}$ 的集合 $U$ 和 $V$，如图。

![图](https://cdn.luogu.com.cn/upload/image_hosting/sa5xlnfc.png)

所以根据 $a+c=a+d=\frac{m}{2}$ 和 $a+b+c+d=m$，发现 $c=d$ 和 $a=b$，故这样取是合法的，总数为 $dp_{n,\frac{m}{2}}^2$，且每种情况都可以用此方法唯一表示。

之后我们考虑出现空集的情况。若 $c=d=0$，则 $U$ 和 $V$ 相同，有 $dp_{n,\frac{m}{2}}$ 种情况。若 $a=b=0$，则 $U$ 和 $V$ 无交集，则每一种 $U$，对应的 $V$ 有且只有一种，故只有 $dp_{n,\frac{m}{2}}$ 种情况。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+5,P=998244353;int n,m,a[N],dp[N];
int main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	cin>>n;for(int i=1;i<=n;i++) cin>>a[i],m+=a[i];
	dp[0]=1;for(int i=1;i<=n;i++) for(int j=m;j>=a[i];j--) dp[j]=(dp[j]+dp[j-a[i]])%P;
	cout<<(m%2?0:((1ll*dp[m/2]*dp[m/2]%P-2ll*dp[m/2]%P)%P+P)%P);
	return 0;
}
```

---

### 题解 9：ARC214 C - Divide into 4 Teams 题解

- 作者：DrAlfred（UID 583610）
- 发布时间：2026-02-09 13:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/alslb015

摘要：dp

[传送门：https://www.luogu.com.cn/problem/AT_arc214_c](https://www.luogu.com.cn/problem/AT_arc214_c)

## 题意

有 $n$ 个正整数 $p_1, p_2, \dots, p_n$。需要把它们划分成四个不交的非空集合 $A, B, C, D$，使得 $\sum A = \sum B$ 且 $\sum C = \sum D$。求方案数对 $998244353$ 取模的结果。$4 \le n \le 500, \sum p \le 10^5$。

## 分析思路

考虑把 $(\sum A - \sum B, \sum C - \sum D)$ 看作二维向量。决策的过程就是在每一位选 $(p_i, 0), (-p_i, 0), (0, p_i), (0, -p_i)$，最终组成 $\vec{0}$ 的方案数。

这样做状态数是 $O(nV^2)$ 的，不能接受。根本在于两维的决策不独立。考虑曼哈顿转切比雪夫。决策的过程相当于在每一位独立地，先在 $(\frac{p_i}{2}, \frac{p_i}{2}), (-\frac{p_i}{2}, -\frac{p_i}{2})$ 中选一个，再在 $(\frac{p_i}{2}, -\frac{p_i}{2}), (-\frac{p_i}{2}, \frac{p_i}{2})$ 中选一个。这样两维的决策就独立了。

设 $f_{i, j}$ 表示前 $i$ 个数，某一维为 $j$ 的方案数。每一位在这一维上的决策是 $+\frac{p_i}{2}$ 或 $-\frac{p_i}{2}$。转移直接背包即可。我们不太希望转移有负数，所以直接 dp 只统计加，凑出总和的一半的方案数，决策只有选或不选。

但是可能会出现空集的情况。我们可以先算出总方案数，然后减去至少有一维为空集的方案数，也即一维在上述决策过程第一步只用了其中一个向量。答案即为 $f_{n, \frac{\sum p}{4}}^2 - 2 \times f_{n, \frac{\sum p}{4}}$。dp 的过程不用真的针对 $\frac{p_i}{2}$，上述只是分析。

## 代码

```cpp
#include <bits/stdc++.h>
#include "alfred/math/mod-int.hpp"
using namespace std;
const int N = 501;
int n, tot, a[N];
inline void optimizeIO(void) {
    ios::sync_with_stdio(false);
    cin.tie(NULL), cout.tie(NULL);
}
m998 f[100010];
int main(int argc, char const *argv[]) {
    optimizeIO(), cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i], tot += a[i];
    }
    const int len = tot / 2;
    if (tot % 2 == 1) {
        cout << "0\n";
        return 0;
    }
    f[0] = 1;
    for (int i = 1; i <= n; i++) {
        for (int j = len; j >= a[i]; j--) {
            f[j] += f[j - a[i]];
        }
    }
    cout << f[len] * (f[len] - 2) << '\n';
    return 0;
}
```

---

### 题解 10：题解：AT_arc214_c [ARC214C] Divide into 4 Teams

- 作者：2020luke（UID 689810）
- 发布时间：2026-02-10 12:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5d961q08

好题。分析 $\sum \{A\cup C\}=\sum \{B\cup D\}=\frac{sum}{2}$。

设 $A\cup C=P,B\cup C=S$ 有 $P\in X,S\in X$，此时建立了 $\{A,B,C\}\rightarrow\{P,S\}$ 的映射。这时能发现选定 $P,S$ 后可以**唯一**选出 $A,B,C,D$。因为满足 $C$ 为 $P,S$ 的交集，$A,B$ 分别为 $P,S$ 的对称差，所以能选出唯一情况形成双射。

那么我们发现选的答案集合和 $P,S$ 两集合可以形成双射 $\{A,B,C,D\}\leftrightarrow \{P,S\}$。由于 $C$ 为 $P,S$ 的交集，$A,B$ 分别为 $P,S$ 的对称差，且所有集合都不为空，所以 $P\neq S,P\cap S\neq\varnothing$。
考虑设由 所有 $\sum=\frac{sum}{2}$ 的选点集合 所形成的集合为 $X$。所以我们只要在 $X$ 中找到满足条件的这两种集合 $P,S$ 的数量也就是答案，对于一个 $P$ 有两种选 $S$ 的方法不满足上述条件（$S=P$ 和 $S=\overline P$），答案就是 $|X|(|X|-2)$。dp 维护。

[code](https://atcoder.jp/contests/arc214/submissions/73145172)

---

### 题解 11：题解：AT_arc214_c [ARC214C] Divide into 4 Teams

- 作者：include13_fAKe（UID 490484）
- 发布时间：2026-02-10 13:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v4dv8pfn

# C - Divide into 4 Teams

建议难度：绿

[洛谷 Link](https://www.luogu.com.cn/problem/AT_arc214_c)、[AtCoder Link](https://atcoder.jp/contests/arc214/tasks/arc214_c)。

看到数据范围就知道是裸的背包问题。

分成四个集合，其中两个相等，另外两个也相等。所以**集合 $A$ 和集合 $C$ 的和、集合 $A$ 和集合 $D$ 的和、集合 $B$ 和集合 $C$ 的和、集合 $B$ 和集合 $D$ 的和都相等，且都等于所有数的总和的一半**。

所以可以想到这样的二维划分方式：

$$\boxed{\begin{matrix}
 A & D\\
 C & B
\end{matrix}}$$

其中每行、每列的和都是一半。相当于使用两种方案对集合进行划分。

令划分出总和一半的方案数为 $x$，则答案为 $x^2-2x$。因为选的两个集合不能相同，也不能完全相反。

时间复杂度 $O(n\sum p_i)$。

:::success[代码]

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
} 
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
}
const int mod=998244353;
int n;
int f[114514],g[114514];
int _=0;
#undef int
int main(){
	#define int long long
	f[0]=1;
	n=read();
	while(n--){
		int x=read();
		_+=x;
		for(int i=x;i<=100000;i++){
			g[i]=f[i]+f[i-x];
			g[i]%=mod;
		}
		for(int i=x;i<=100000;i++){
			f[i]=g[i],g[i]=0;
		}
	}
	if(_%2!=0){
		write2(0);
	}
	else	write2(f[_/2]*(f[_/2]-2+mod)%mod);
	return 0;
}//一定要挽回罗琪钧的遗憾啊，一定会挽回罗琪钧的遗憾的！ 
```


:::

机房还是有一大半的同学题是补到这里了的。

---

