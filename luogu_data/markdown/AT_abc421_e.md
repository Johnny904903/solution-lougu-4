# AT_abc421_e [ABC421E] Yacht

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 搜索, 记忆化搜索, 期望
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc421_e

## 题目描述

有五个六面骰子。每个骰子的六个面上分别写有 $A_1, A_2, \ldots, A_6$，每个面朝上的概率均为 $\frac{1}{6}$。

你将使用这五个骰子进行如下单人游戏：

1. 同时掷出全部五个骰子，观察结果，并可以选择保留任意数量（可能为零）的骰子。
2. 对未被保留的所有骰子重新掷一次，观察结果，可以再次选择保留任意数量（可能为零）的骰子。上一步已保留的骰子继续保留。
3. 对仍未被保留的所有骰子进行第三次掷骰，并观察结果。
4. 你可以选择任意一个数 $X$，令 $n$ 为五个骰子中面朝上的数字等于 $X$ 的骰子的个数，则本次游戏的得分为 $nX$ 分。

当你总是采取能使期望得分最大的策略时，求本次游戏的期望得分。

## 输入格式

输入从标准输入读入，格式如下：

> $A_1$  $A_2$  $A_3$  $A_4$  $A_5$  $A_6$

## 输出格式

输出答案。若你的答案与真实值的相对或绝对误差不超过 $10^{-5}$，则视为正确。

## 样例

### 样例输入 #1

```text
1 2 3 4 5 6
```

### 样例输出 #1

```text
14.6588633742
```

### 样例输入 #2

```text
1 1 1 1 1 1
```

### 样例输出 #2

```text
5.0000000000
```

### 样例输入 #3

```text
31 41 59 26 53 58
```

### 样例输出 #3

```text
159.8253021021
```

## 提示

### 样例解释 1

例如，游戏可能如下进行（不一定为最优）：

1. 第一次掷出全部五个骰子，结果为 $3, 3, 1, 5, 6$。保留其中两个 $3$。
2. 对未被保留的三个骰子再次掷骰，结果为 $6, 6, 2$。额外保留两个 $6$。
3. 对剩余未被保留的一个骰子做最后一次掷骰，结果为 $4$。
4. 选择 $X = 6$，此时五个骰子的结果为 $3, 3, 6, 6, 4$，其中为 $6$ 的有 $2$ 个，因此得分为 $12$ 分。

在这种情况下，若每一步都采取最优操作，最终期望得分为 $\frac{143591196865}{9795520512} = 14.6588633742\ldots$

### 样例解释 2

骰子的各面可以有相同的数字。

### 数据范围

- $A_i$ 是 $1$ 到 $100$ 之间的整数。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：AT_abc421_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-08-31 17:36
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/o4ujajwp

概率题。我用的是记搜。

因为骰子只有 $6$ 个面，而且还只有 $5$ 个骰子，所以可以考虑暴力一点的做法——搜索！

但显然完全暴搜是不行的，因此可以考虑记忆化一下。

递归函数传参一个 `vector` $p$（表示当前保留的骰子上显示的数字）以及 $s$（表示当前还能掷多少次）。

为了记忆化，开一个 `map`，传两个参（并成一个 `pair` 来记录），一个 `vector` 表示当前保留骰子情况，还有一个 `int` 表示剩余掷骰子的次数。简单来说，就是递归函数传的两个参数。

每当进到一个新的递归函数，首先看下 `map` 中存过值没有。存过，那就直接返回里边存的值，不浪费时间。如果没有存过，那就得执行之后的操作了。

当然，先要判断一下 $s=0$ 的情况，即需要统计当前分数的情况。枚举你选择哪个 $x$（可以枚举 $i$ 从 $1 \sim 6$，分别表示 $a_1 , a_2 , \dots , a_6$ 六个数，有重复的也无所谓），然后在枚举 $p$ 中数值，如果和 $x$ 相等就加进 $sum$ 里。每枚举完一个 $x$ 就要更新 $ans = \max ( ans , sum )$。然后直接把 $ans$ 给记录进用于记忆化的 `map` 里边，然后直接返回就可以了。是的，没错，这个递归函数的返回值就是期望值。

接下来就是核心环节了。考虑用六进制数表示还没被保留的骰子的投掷情况（没别的，主要是方便循环枚举）。为了之后提取信息更加方便，可以开一个临时 `vector` 存下这个六进制数对应的每个骰子的数值。然后利用二进制枚举这些骰子分别保留与不保留，算出新的 $p$，传参进去，把这所有的期望取最大值（因为题目要求你算出最大的期望值）作为这一种骰子投掷情况的答案。

把所有枚举的六进制数的答案全部累加起来，然后除以枚举的六进制数的个数，就是这一轮的期望值啦。存进 `map` 里进行记忆化，然后返回这个期望值就好咯。

最开始的传参 $p = \varnothing $ 而 $s = 3$。最后直接输出就行了，建议保留 $10+$ 位小数并开 `long double`。

贴个有点丑陋的代码以及它的 [AC 记录](https://atcoder.jp/contests/abc421/submissions/68964799)。
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define fr first
#define se second
#define pb push_back
using namespace std;
int a[10];LD Answer;
map<pair<vector<int>,int>,LD> f;
LD Sol(vector<int> p,int s){
    if(f.count({p,s}))return f[{p,s}];
    if(!s){
        int sum=0,mx=0;
        for(int i=1;i<=6;mx=max(mx,sum),sum=0,i++)
            for(int x:p)if(x==a[i])sum+=x;
        f[{p,s}]=mx;return mx;
    }
    int n=5-p.size(),Pow=1;
    while(n--)Pow*=6;
    n=5-p.size();LD Sum=0;
    for(int st=0;st<Pow;st++){
        LD Max=0.00;int S=st;
        vector<int> add;add.clear();add.pb(0);
        for(int i=1;i<=n;i++)add.pb(a[S%6+1]),S/=6;
        for(int bl=0;bl<(1<<n);bl++){
            vector<int> w=p;
            for(int i=1;i<=n;i++)
                if(bl&(1<<i-1))w.pb(add[i]);
            Max=max(Max,Sol(w,s-1));
        }
        Sum+=Max;
    }
    f[{p,s}]=Sum/Pow;return f[{p,s}];
}
int main(){
    for(int i=1;i<=6;i++)cin>>a[i];
    Answer=Sol({},3);printf("%.10Lf\n",Answer);
    return 0;
}
```

如果本篇题解对你有帮助的话，还麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc421_e [ABC421E] Yacht

- 作者：xAlec（UID 667558）
- 发布时间：2025-09-21 16:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3fmnxqrj

### Solution

其实这题第一反应是想贪心直接搞（？

但是我们很明显需要考虑期望 dp，由于结果的多情况需要考虑一下倒推。

考虑设计状态，首先我们需要知道剩余的操作次数 $i$，其次是已确定的骰子个数 $j$，同时由于数值会有 $6$ 种，压位 $6$ 进制数 $S$ 来存已确定骰子的点数集合，那么我们得到 $f_{i,j,S}$ 作为期望值。

以下下标（操作数、状态位数等）都从 $0$ 开始。

考虑 $f_{i,j,S}$ 的初始状态，你注意到我们要倒推，可以预处理 $f_{0,5,S}$ 即对所有结果的点数集合进行枚举，同时可知我们的答案状态为 $f_{3,0,0}$。

对于 $f_{i,j,S}$，肯定是从 $i - 1$ 转移而来，由于总状态是定的，也就是说我们知道已确定的点数集合 $S$（$6^j$ 种）和未确定的点数集合 $T$（$6^{5-j}$ 种），那么下一次直接枚举未确定的点数集合的保留结果集合（$2^{5-j}$ 种），同时更新 dp 即可。

则我们推出转移方程：

$$
maxv = \max\limits_{st = 0}^{2^{5-j}}{f_{i-1,j + \operatorname{popcount}(st),S\cup T}}

\\

f_{i,j,S} \leftarrow f_{i,j,S} + \frac{1}{6^{5-j}} \cdot maxv
$$

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define inf 0x3f3f3f3f3f3f3f3f

int a[7];
int pw6[7];
int ton[7];
double F[4][7][8005];

signed main() {
    for (int i = 0; i < 6; i++)
        scanf ("%lld", &a[i]);
    pw6[0] = 1;
    for (int i = 1; i < 6; i++)
        pw6[i] = pw6[i - 1] * 6;
    
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < pw6[i]; j++)
            F[0][i][j] = ~inf;
    }
    for (int i = 0; i < pw6[5]; i++) {
        int tmp = i;
        int maxv = 0;

        memset(ton, 0, sizeof(ton));

        for (int j = 1; j <= 5; j++) {
            ton[tmp % 6]++;
            tmp /= 6;
        }

        for (int j = 0; j < 6; j++) { // 钦定 a[j] 为保留骰子
            int apr_cnt = 0;

            for (int k = 0; k < 6; k++) {
                if (a[j] == a[k])
                    apr_cnt += ton[k];
            }

            maxv = max(maxv, apr_cnt * a[j]);
        }

        F[0][5][i] = maxv;
    } 
	// 预处理递推初始状态 F[0][5][S]

    for (int tim = 1; tim <= 3; tim++) {
        for (int keep = 0; keep < 6; keep++) {
            for (int i = 0; i < pw6[keep]; i++) { // 枚举已确定的骰子的投掷状态
                for (int j = 0; j < pw6[5 - keep]; j++) { // 枚举未确定的骰子的投掷状态
                    double maxv = 0;

                    for (int st = 0; st < (1 << (5 - keep)); st++) { // 枚举未确定的骰子是否确定的状态
                        int past = i;
                        int now = j;

                        for (int k = 0; k < 5 - keep; k++) {
                            if ((st >> k) & 1) 
                                past = past * 6 + now % 6; // 6进制压位
                            now /= 6;
                        }

                        int more = __builtin_popcount(st);
                        maxv = max(maxv, F[tim - 1][more + keep][past]);
                    }

                    F[tim][keep][i] += maxv / pw6[5 - keep]; // 因为是期望值所以要乘上选出该状态的概率
                }
            }
        }
    }

    printf ("%.6lf\n", F[3][0][0]);
    return 0;
}
```

---

### 题解 3：题解：AT_abc421_e [ABC421E] Yacht

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-08-30 21:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6lwrlt4x

## AT_abc421_e [ABC421E] 快艇 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc421_e)

### 题目大意

你有 $5$ 个六面体骰子，其六面数字分别为 $A_1,...A_6$，并且所有骰子一模一样，每个面朝上的概率都是 $\frac{1}{6}$。

所有骰子起初都没有被封存，现在执行以下操作三次：

- 掷出所有没有封存的骰子。
  
- 在其中选择一些（可以全部，也可以不选）的骰子封存起来。

将最后所有封存的骰子和没有封存的骰子最后一次掷出朝上的数字计分。假设这五个数字有 $n$ 个 $X$，则 $X$ 得分为 $nX$，选择所有 $X$ 得到最大的得分。

问最优策略下，期望最大得分。

### 思路及实现

~~题面对我一点点误导性。~~

---

发现这个问题规模还是较大，没法一眼看出。而有和这个问题相同的更小规模的问题。例如，只重复一次上述操作，显然，我们只需要枚举未封存的筛子可能出现的情况和概率，并对每种情况选择最大得分。

显然，除此之外，已经封存了多少骰子，以及他们的数字也影响答案。

---

记 $calc(S)$ 为 $S$ 集的最大得分。这个答案很简单可以求得。

```cpp
ll calc(multiset<ll> s)
{
	map<ll, ll> cnt;
	for (auto x : s) cnt[A[x]]++;
	ll ans = 0;
	for (auto p : cnt)
		ans = max(ans, p.first * p.second);
	return ans;
}
```

需要注意这里有一个坑，就是题目的样例二，当骰子多面一样时，即使是编号不同的面，依旧可以公用 $n$，故记录值对应数量。

可以证明，上述过程是 $O(1)$ 的。

---

我们设 $dp(k, S)$ 表示还有 $k$ 次投筛机会，并且已经封存了 $S$ 可重集的骰子。

我们计算 $c = 5 - |S|$，其中 $|S|$ 是 $S$ 中元素的数量。然后枚举 $c$ 个六面骰子可能的结果组合。

此处，通过 DFS 枚举再去重可能有些麻烦。注意到此处是六面骰子，所以等同于 $1,...,6$ 这些数字，每个数字选择可以为零的一些，并且总共选择 $c$ 个的组合数。因此枚举 $c_1$ 在 $[0, c]$，$c_2$ 在 $[0, c - c_1]$，以此类推，最后 $c_6=c-c_1-c_2-c_3-c_4-c_5$。然后 $c_1$ 个 $1$、$c_2$ 个 $2$，以此类推组合起来的就是新投出来的集合，记作 $T$。

而 $T$ 出现的概率，则可以通过 $(\frac{1}{6})^c$ 计算单位概率，以及多少种情况可以产生 $T$（因为 $T$ 中有重复）。情况是 $\frac{k!}{c_1!c_2!c_3!c_4!c_5!c_6!}$，预处理五以内的阶乘即可 $O(1)$ 得出 $T$ 的概率。

若 $k = 1$，无论投出什么情况，只能让 $S$ 接受 $T$，并计算 $calc(S \cup T)$。将其乘以 $T$ 出现的概率并累加即是答案。

若 $k = 2$，则要在 $T$ 中选择一部分 $P$ 接受。~~因为数据范围小可以随意挥霍~~，我们枚举 $P$ 作为 $T$ 的子集，并且计算 $calc(S \cup P)$，取出所有 $P$ 下的最大值，并将之乘以概率累加即是答案。

至于如何枚举 $P$ 作为子集。这里不是位掩码下的表达方式，但是我们考虑枚举 $T$ 的模式。枚举 $0 \le t_1 \le c_1$，$0 \le t_2 \le c_2$ 以此类推即可。

---

~~我的代码实现得可能有些不好~~，但是在这样小的数据下还是能过的。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll A[7];
ll fac[10];
ll calc(multiset<ll> s)
{
	map<ll, ll> cnt;
	for (auto x : s) cnt[A[x]]++;
	ll ans = 0;
	for (auto p : cnt)
		ans = max(ans, p.first * p.second);
	return ans;
}
map<pair<ll, multiset<ll> >, double> mem;
double dp(ll k, multiset<ll> s)
{
	if (mem.find(make_pair(k, s)) != mem.end()) return mem[make_pair(k, s)];
	ll c = 5 - s.size();
	double single_p = pow(1.0 / 6, c), ans = 0;
	for (int c1 = 0; c1 <= c; c1++)
		for (int c2 = 0; c2 <= c - c1; c2++)
			for (int c3 = 0; c3 <= c - c1 - c2; c3++)
				for (int c4 = 0; c4 <= c - c1 - c2 - c3; c4++)
					for (int c5 = 0; c5 <= c - c1 - c2 - c3 - c4; c5++)
					{
						int c6 = c - c1 - c2 - c3 - c4 - c5;
						ll ca = fac[c], cb = fac[c1] * fac[c2] * fac[c3] * fac[c4] * fac[c5] * fac[c6];
						double p = single_p * ca / cb;
						if (k == 1)
						{
							multiset<ll> now = s;
							for (int i = 1; i <= c1; i++) now.insert(1);
							for (int i = 1; i <= c2; i++) now.insert(2);
							for (int i = 1; i <= c3; i++) now.insert(3);
							for (int i = 1; i <= c4; i++) now.insert(4);
							for (int i = 1; i <= c5; i++) now.insert(5);
							for (int i = 1; i <= c6; i++) now.insert(6);
							ans += p * calc(now);
						}
						else
						{
							double mx = 0;
							for (int t1 = 0; t1 <= c1; t1++)
								for (int t2 = 0; t2 <= c2; t2++)
									for (int t3 = 0; t3 <= c3; t3++)
										for (int t4 = 0; t4 <= c4; t4++)
											for (int t5 = 0; t5 <= c5; t5++)
												for (int t6 = 0; t6 <= c6; t6++)
												{
													multiset<ll> now = s;
													for (int i = 1; i <= t1; i++) now.insert(1);
													for (int i = 1; i <= t2; i++) now.insert(2);
													for (int i = 1; i <= t3; i++) now.insert(3);
													for (int i = 1; i <= t4; i++) now.insert(4);
													for (int i = 1; i <= t5; i++) now.insert(5);
													for (int i = 1; i <= t6; i++) now.insert(6);
													mx = max(mx, dp(k - 1, now));
												}
							ans += p * mx;
						}
					}
	return mem[make_pair(k, s)] = ans;
}
int main()
{
	fac[0] = 1; for (int i = 1; i <= 9; i++) fac[i] = fac[i - 1] * i;
	for (int i = 1; i <= 6; i++)
		scanf("%lld", &A[i]);
	printf("%.10f\n", dp(3, *new multiset<ll> ()));
	return 0;
}
```

---

### 题解 4：题解 AT_abc421_e [ABC421E] Yacht

- 作者：JuRuoOIer（UID 476093）
- 发布时间：2025-09-08 16:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sdsr4wol

# 题解 AT_abc421_e [ABC421E] Yacht

[其他题](https://www.luogu.com/article/4kcfxgq3)

首先注意到扔一次可能的情况数是 $6^5=7776$ 种，所以显然没法爆搜，因为爆搜起码是 $O((6^5)^3))$ 的，还有各种常数不算，所以显然不行。

然后期望题就是推式子和 dp 了。其实我个人还是看数据范围，这题明显不是推式子的数据范围，于是基本上锁定期望 dp。然后状态和转移就比较显然了：设 $dp_{i,S}$ 表示剩余 $i$ 次投掷，且已经锁定的骰子集合为 $S$，然后转移直接爆搜这次所有可能的结果及枚举这些结果的子集即可，这样其实总的就是一个枚举所有可能性外加枚举子集确定锁谁，总复杂度是 $O((6^5)\times(2^5))$。

---

