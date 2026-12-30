# AT_agc048_b [AGC048B] Bracket Score

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc048_b

## 题目描述

在本题中，我们考虑由 `(`、`)`、`[`、`]` 组成的字符串。

当字符串 $x$ 满足以下**任意一项**条件时，称其为**良好括号序列**：

- $x$ 是空字符串。
- 存在一个良好括号序列 $s$，将 `(`、$s$、`)` 按此顺序连接后得到 $x$。
- 存在一个良好括号序列 $s$，将 `[`、$s$、`]` 按此顺序连接后得到 $x$。
- 存在非空的良好括号序列 $s$ 和 $t$，将 $s$、$t$ 按此顺序连接后得到 $x$。

例如，`[]`、`([()])`、`()[()]` 等是良好括号序列，而 `())`、`([)]` 等不是良好括号序列。

给定一个偶数 $N$，以及长度为 $N$ 的整数序列 $A$ 和 $B$。对于长度为 $N$ 的良好括号序列 $s=s_1s_2\cdots s_N$，定义 $s$ 的分数如下：

- $s$ 的分数为各个字符分数的总和。
- 第 $i$ 个字符（$1\leq i\leq N$）的分数：若 $s_i$ 是 `(` 或 `)`，则为 $A_i$；若 $s_i$ 是 `[` 或 `]`，则为 $B_i$。

请你求出长度为 $N$ 的良好括号序列可能取得的最大分数。

## 输入格式

输入按以下格式从标准输入给出：

> $N$ $A_1$ $A_2$ $\cdots$ $A_N$ $B_1$ $B_2$ $\cdots$ $B_N$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
4
4 2 3 1
2 3 2 4
```

### 样例输出 #1

```text
12
```

### 样例输入 #2

```text
10
866111664 844917655 383133839 353498483 472381277 550309930 378371075 304570952 955719384 705445072
178537096 218662351 231371336 865935868 579910117 62731178 681212831 16537461 267238505 318106937
```

### 样例输出 #2

```text
6629738472
```

## 提示

## 限制条件

- $2\leq N\leq 10^5$
- $N$ 是偶数
- $1\leq A_i\leq 10^9$
- $1\leq B_i\leq 10^9$
- 所有输入的数均为整数。

## 样例解释 1

当 $s= ()[] $ 时，分数为 $A_1+A_2+B_3+B_4=12$，这是最大的分数。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_agc048_b [AGC048B] Bracket Score

- 作者：jcs_pp（UID 1367432）
- 发布时间：2026-12-29 09:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4f0avfip

注意到若一对括号所在位置奇偶性相同，则一定不合法，否则一定可以构造出一种合法方案。

那么问题转化成了：选择几对奇偶性不同的位置，填上中括号，其余位置填上小括号。

用反悔贪心的思想，先全填小括号，再选一些位置改成中括号，把位置 $i$ 和 $j$ 改称一对中括号的贡献就是 $b_i - a_i + b_j - a_j$。

用单调队列维护一下，每次取出一奇一偶两个贡献最大的位置，若贡献和为正就加上，否则退出。

```
#include <bits/stdc++.h>
using namespace std;

#define rep(i, a, b) for(int i = (a); i <= (b); ++i)
#define repb(i, a, b) for(int i = (a); i >= (b); --i)

typedef long long ll;
const int N = 2e5 + 5;

int n;
int a[N], b[N];

priority_queue<int> odd, even;
ll ans;

int main() {
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	
	cin >> n;
	rep (i, 1, n) cin >> a[i];
	rep (i, 1, n) cin >> b[i];
	
	rep (i, 1, n) {
		if (i & 1) odd.push(b[i] - a[i]);
		else even.push(b[i] - a[i]);
		ans += a[i];
	}
	
	while (!even.empty()) {
		if (even.top() + odd.top() > 0) ans += even.top() + odd.top(), even.pop(), odd.pop();
		else break;
	}
	
	cout << ans << '\n';
	
	return 0;
}

```

---

### 题解 2：[AGC048B] Bracket Score 题解

- 作者：墨笙_Mooos（UID 78216）
- 发布时间：2022-11-22 10:13
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/9kq6h6et

神奇但合理的人类智慧。做出来这道题的人思维能力肯定不差。

---

首先，我们令答案对应的括号序列中，所有填入中括号的位置集合 $\left\{x_1, x_2, x_3, x_4, \cdots\right\}$。

括号序列中，对于一对配对的中括号 $(l, r)$，中间一段长度为 $r - l + 1$ 的括号序列应当可以匹配，所以 $r - l + 1$ 一定是偶数。也就是说，$l$ 与 $r$ 的奇偶性必定不相同。对应到 $x_i$ 序列中，就是奇数项与偶数项数量相同。

而反过来考虑，是不是 $x_i$ 序列中奇数项与偶数项数量相同，就必定有解呢？

让我们来尝试对这样一组序列 $x_i$ 构造一组合法的括号序列。

* 将 $x_i$ 升序排序。
* 对于所有相邻两项奇偶性不同的位置，我们填入 ```[()()...()()]```，然后把这两个数删掉，再找下一个相邻两项奇偶性不同的位置。
  * 如果发现要填的段已经有部分被填充也没有关系，只要把没有填充的部分提取出来再填入 ```[()()...()()]``` 即可，这样就不会影响到已经填充的部分。
  * 此时总长度和已被填充的部分长度都是偶数，所以剩余未填部分长度也为偶数，必定可以填充。
* 所有 $x_i$ 都被使用过后，可能还有空缺部分，我们同样把没有填充的部分提出，按照 ```()()...()()``` 的方式填入。

由于 $x_i$ 中奇数项与偶数项数量相同，所以必定可以把 $x_i$ 中所有数都使用一次。

有了这样的构造，我们只要把奇数项和偶数项从大到小成对丢进 $x_i$，直到填圆括号更优为止。

---

在代码实现的时候，我们可以把题目给定的 $A_i$ 与 $B_i$ 作差，再讨论是否要使用中括号。

> Talk is cheap, show me the code.

```cpp
ll n, a[2][100010], t, Ans;
int main ()
{
	std::cin.tie (nullptr), std::ios::sync_with_stdio (false);
	cin >> n;
	For (i, 1, n) cin >> t, Ans += t, a[i & 1][(i + 1) >> 1] = -t;
	For (i, 1, n) cin >> t, a[i & 1][(i + 1) >> 1] += t;
	sort (all (a[0], n / 2), greater<ll> ());
	sort (all (a[1], n / 2), greater<ll> ());
	For (i, 1, n / 2)
		if (a[0][i] + a[1][i] > 0) Ans += a[0][i] + a[1][i];
		else break;
	cout << Ans << endl;
	return 0;
}
```

---

### 题解 3：题解：AT_agc048_b [AGC048B] Bracket Score

- 作者：ziyanlin2013（UID 1065422）
- 发布时间：2025-01-20 11:14
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/bfddulsp

# 题解：AT_agc048_b [AGC048B] Bracket Score

[题目传送门](https://www.luogu.com.cn/problem/AT_agc048_b)

# 简要题意
给定每个位置放中括号和小括号的得分，求一个合法括号串，使得其得分最大。

# 解题思路
先考虑仅有小括号的情况：因为右括号和左括号的得分一样，所以只要有偶数个相同的括号，就一定能组成合法的括号序列。  

但是，现在加入了中括号，考虑以下结论：

**一对中括号内必定有偶数个括号，如果仅有奇数个，不能形成合法括号串。**

例子：   
1.  `([)])`  不合法。
2.  `([()()])`  合法。

即一对中括号的下标奇偶性不同，考虑先将括号序列全变成小括号，然后用大根堆维护最大权值（其实只需要排序就行了），具体实现看代码。
# 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=1e5+5;
ll n,a[N],b[N];
ll ans;
priority_queue<ll> q1,q2;//大根堆
int main(){
	cin>>n;
	for (int i=1;i<=n;i++){
		cin>>a[i];
		ans+=a[i];
	}
	for (int i=1;i<=n;i++){
		cin>>b[i];
		if(i%2==0) q1.push(b[i]-a[i]);//偶数
		else q2.push(b[i]-a[i]);//奇数
	}
	while(!q1.empty()&&!q2.empty()){
		ll u=q1.top();
		q1.pop();
		ll v=q2.top();
		q2.pop();
		if(u+v>=0){//小于 0 不优，不要加入答案计算
			ans+=u+v;
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 4：题解：AT_agc048_b [AGC048B] Bracket Score

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-02-02 13:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/khgm5l6x

# AT_agc048_b

## 前言

还是比较水的题！还可以写题解！

## 思路

首先，考虑使用鸡兔同笼的思想，先把所有的当成 `()`，然后考虑替换是否是优的即可，设 $c_i = b_i - a_i$ 表示每个位置。

注意到在合法括号串中每一对括号的位置一奇一偶。

:::info[证明]
因为一对括号之间一定是合法括号串，而合法括号串长度为偶数，所以一对括号的位置一定不同奇偶。
:::

因此每次取出奇数的最大值，偶数的最大值替换看是否优就可以了。

## code

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
const int N = 1e5 + 5;

int n, a[N], b[N];

void please_ac(){
	cin >> n;
	for (int i = 1; i <= n; i ++ ) cin >> a[i];
	for (int i = 1; i <= n; i ++ ) cin >> b[i];
	
	int now = 0;
	for (int i = 1; i <= n; i ++ ) now += a[i];
	
	vector <int> a_, b_;
	for (int i = 1; i <= n; i += 2) a_.push_back(b[i] - a[i]);
	for (int i = 2; i <= n; i += 2) b_.push_back(b[i] - a[i]);
	sort(a_.begin(), a_.end()), sort(b_.begin(), b_.end());
	
	int ans = now;
	for (int i = n / 2 - 1; i >= 0; i -- )
		now += a_[i] + b_[i], ans = max(ans, now);
	
	cout << ans << "\n";
}

signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);

    int T_T = 1;
    // cin >> T_T;
    while (T_T -- ) please_ac();
}

/*
 * Author: zyx
 * UID: 1387277
 * Start: 09:36
 * Ways: 09:41
 * Code: 09:46
 * Debug: 
 */
```
:::

---

### 题解 5：题解：AT_agc048_b [AGC048B] Bracket Score

- 作者：xzy_AK_IOI（UID 1183074）
- 发布时间：2026-04-07 21:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ohubd9vh

#### 思路分析

首先把所有括号全部改为小括号，这样的权值为 $\sum a_i$，然后将所有 $b_i \leftarrow b_i-a_i$。那么若我们将一个小括号改为中括号，总权值就要加上 $b_i$。

那么推一下将哪些括号改为中括号还能使序列合法，不难发现，设改为中括号的序列下表为递增数列 $c$，长度为 $m$，那么合法时当且仅当 $c$ 数列中奇数个数与偶数个数相同，可以手模一下得到。

那么就简单了，将奇数位和偶数位的 $b_i-a_i$ 分别排序，然后每次取出两序列中的最大值，看它们的和是否大于 $0$，如果是就加上它们的和，否则退出循环。


代码就不放了。

---

### 题解 6：题解：AT_agc048_b [AGC048B] Bracket Score

- 作者：sgweo8ys（UID 203501）
- 发布时间：2024-12-07 16:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/l9p1ftqo

### 题目描述
长度为 $n$ 的字符串 $S$ 仅有小括号和中括号组成。

现在给定长度为 $n$ 的两个序列 $ A $ 和 $ B $。

我们定义一个合法串 $ S $ 的分数如下：

- 如果 $ S_i= $ ```(``` 或 $ S_i= $ ```)```，那么第 $ i $ 位贡献的分数为 $ A_i $。

- 如果 $ S_i= $ ```[``` 或 $ S_i= $ ```]```，那么第 $ i $ 位贡献的分数为 $ B_i $。

求 $ S $ 可能的最大分数是多少。

其中 $2\le n \le 10^5, 1\le A_i, b_i \le 10^9$，$n$ 为偶数。

### 题解

提供一种不需要脑子（但是需要时间）的做法。

首先，显然地，这题虽然是括号匹配，但实际上是引号匹配，因为左括号和右括号不区分贡献。

尝试考虑 dp，用栈模拟引号匹配。

容易发现，任何一个引号串过栈之后都会形如 $0101010\dots$ 或者 $1010101\dots$，其中 $0$ 代表小引号， $1$ 代表大引号。

于是只要记录当前栈顶是 $0$ 还是 $1$，栈长是多少即可。复杂度 $O(n ^ 2)$。

这显然还是无法通过，dp 算了太多不必要的数据。

考虑先让答案最大，即每个位置贪心的选择最大的权值，这样形成的串过栈之后依然会形如 $010101\dots$ 或 $101010\dots$。

我们假设 $a_i$ 表示第 $i$ 位贪心选的是小引号（$0$）还是大引号（$1$)。

接下来一个很重要的观察：这个结构其实相当稳定，我们不可能通过改很少的位置去让他变得合法。

事实上，一个长度为 $2k$ 的过栈之后的串，我至少要修改 $k$ 个位置才能让他变成合法。

然后去慢慢考虑修改每个位置会变成什么，就能得到最终的结论。

下面直接给出结论：

1. 对于一个合法的串，修改一个位置（将 $0$ 变成 $1$ 或者将 $1$ 变成 $0$）只能让他变成 $01$ 或者 $10$。我们设 $f(i)$ 表示修改 $i$ 变成的串。
   
2. 修改多个位置，变成的串是 $f$ 的拼接（任意顺序），比如 $f(1) = 01,f(2) = 01, f(3) = 10$，那么修改 $1$ 和 $2$ 就是 $0101$，修改 $1$ 和 $3$ 就是空串。这也就是说对于一个匹配串，我们只会修改若干个 $f$ 相同的位置。

   
3. 对于一个合法的串 $[1, n]$，$f(1)$ 的第一个字符与 $a_1$ 相反，比如 $a_1 = 0$ 则 $f(1) = 10$，然后对于所有的 $i \ge 2$，如果 $a_i = a_{i -1}$ 那么 $f(i) = \neg f(i - 1)$，否则 $f(i) = f(i - 1)$。

证明暂时不会。

不妨设贪心后得到的串是 $01010101\dots$。那么在开头，结尾和每相邻两段 $01$ 之间，我们需要让这个合法匹配变成若干个 $10$。

而在每一个 $0$ 和 $1$ 之间，我们需要让这个合法匹配变成若干个 $01$。假设变成了 $010101$，那么在外面套上 $01$ 之后就是 $00101011$，也就是 $1010$。容易发现他变到了 $01$ 外面的同时也变成了若干个 $10$，这样依然是好的。

于是我们先贪心选，得到一个过栈后的串（有多种匹配可以任意选），记录剩下的位置。

然后枚举每个位置，判断他的 $f$ 是否符合条件，如果符合那么他就可以作为改变的位置，否则就不行。（注意贪心剩下的位置一定是符合的）

在符合的位置下贪心地选择 $k$ 个代价最小的修改即可。（其中 $2k$ 是贪心剩下的串的长度）

使用 $\text{nth-element}$，复杂度为 $O(n)$，疑似优于 $\text{std}$。

### 代码

代码同样很短。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;

const int N = 100010;

int n, a[N], b[N], r[N], st[N], top, used[N];
LL ans;

int main()
{
    scanf("%d", &n);
    for(int i = 1; i <= n; i++) scanf("%d", a + i);
    for(int i = 1; i <= n; i++) scanf("%d", b + i);
    for(int i = 1; i <= n; i++){
        ans += max(a[i], b[i]);
        r[i] = (a[i] > b[i]);
        if(top && r[st[top]] == r[i]) top--;
        else st[++top] = i;
    }
    for(int i = 1; i <= top; i++) used[st[i]] = 1;

    int k = top / 2, now = -1, bi = r[st[1]], dr = 1, lst = -1;
    vector <int> w;
    for(int i = 1; i <= n; i++){
        if(used[i]){
            dr ^= 1;
            w.emplace_back(-min(a[i] - b[i], b[i] - a[i]));
            continue;
        }
        if(now == -1) now = (r[i] ^ 1);
        else if(r[i] == lst) now ^= 1;
        lst = r[i];
        if(now == (bi ^ dr)) w.emplace_back(-min(a[i] - b[i], b[i] - a[i]));
    }
    nth_element(w.begin(), w.begin() + k - 1, w.end());
    for(int i = 0; i < k; i++) ans -= w[i];
    printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 7：[AGC048B] Bracket Score

- 作者：StayAlone（UID 409236）
- 发布时间：2023-05-02 11:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1qiwe8oi

考虑先全放小括号，那么答案就是 $\sum_{i=1}^n a_i$。

记 $d_i=b_i-a_i$。那么将一个小括号换成一个中括号后，答案的变化量就是 $d_i$。

一个显然的性质：位置 $(i,j)$ 能同时从小括号变成中括号，当且仅当 $i$ 和 $j$ 的奇偶性不同。

所以将 $d_i$ 按照奇偶性放到两个优先队列里，从两个优先队列里分别取出最大的，若和为正数，就累加到答案中。

[AC code record](https://www.luogu.com.cn/record/109377094)
```cpp
int n, a[MAXN], b[MAXN];
ll ans, d[MAXN];
priority_queue <int> q[2];

int main() {
	read(n); rer(i, 1, n, a); rer(i, 1, n, b);
	rep1(i, 1, n) ans += a[i], d[i] = b[i] - a[i], q[i & 1].emplace(d[i]);
	while (q[0].size() && q[1].size()) {
		ll t1 = q[0].top(); q[0].pop();
		ll t2 = q[1].top(); q[1].pop();
		if (t1 + t2 > 0) ans += t1 + t2;
		else break;
	} printf("%lld\n", ans);
	rout;
}

```

---

### 题解 8：题解：AT_agc048_b [AGC048B] Bracket Score

- 作者：Rain_chr（UID 684254）
- 发布时间：2026-12-03 10:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tteg7xsl

括号方向是不重要的，于是原题等价为给每个位置赋 $0/1$，赋 $0/1$ 分别有对应的权值，要求赋出来的字符串可以通过删除相邻 $00$ 或 $11$ 删空。

这是经典问题，奇数位翻转后等价于删除 $01$ 或 $10$，因此只要 $01$ 个数相等就能删空。

于是将奇数位反转后，问题变成选出 $n\over 2$ 个 $1$，每个位置选 $0$ 和 $1$ 分别有权值，要求权值最大，直接排序后贪心即可。

:::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+10;
int a[N],b[N];
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    int n;
    cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i];
    for(int i=1;i<=n;i++) cin>>b[i];
    for(int i=2;i<=n;i+=2) swap(a[i],b[i]);
    int sum=0;
    vector<int> v(n);
    for(int i=1;i<=n;i++) sum+=a[i],v[i-1]=b[i]-a[i];
    sort(v.begin(),v.end(),greater<int>());
    for(int i=0;i<n/2;i++) sum+=v[i];
    cout<<sum;
    return 0;
}
```

---

### 题解 9：#66ccff

- 作者：IntoTheDusk（UID 784829）
- 发布时间：2025-11-24 09:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qc7dt07g

::::info[题意]
给出两个长度为 $n$ 的序列 $a_{1 \dots n}$ 和 $b_{1 \dots n}$，你需要构造一个长度为 $n$ 的合法括号序列 $s_{1 \dots n}$，这个括号序列由 $\texttt{(},\texttt{)},\texttt{[},\texttt{]}$ 构成。对于任意一位 $i$，若 $s_i \in \{\texttt{(},\texttt{)}\}$，则其价值为 $a_i$；若 $s_i \in \{\texttt{[},\texttt{]}\}$，则其价值为 $b_i$。你需要最大化这个括号序列的价值。你只需要输出这个最大的价值即可。

$n \le 10^5,a_i,b_i \le 10^9$。
::::

类似反悔贪心，我们先全部选小括号。之后，我们考虑将一部分小括号替换为中括号。容易发现，对于 $(x,y)$，若 $x \not\equiv y (\bmod 2)$，则我们一定可以令 $s_x \leftarrow \texttt{[},s_y \leftarrow \texttt{]}$。这样，我们所增加的代价就是 $a_y+b_y-a_x-b_x$。

于是，我们可以维护两个大根堆，第一个堆放下标为奇数的位置的 $a_i-b_i$，第二个堆放下标为偶数的位置的 $a_i-b_i$。这样，我们每次替换一定可以取出两个堆的堆顶 $x,y$，看看是否有 $a_y+b_y-a_x-b_x \ge 0$。如果是，我们就把答案加上这一部分；否则直接退出即可。

时间复杂度 $\mathcal{O}\left(n \log n\right)$。

::::success[一份 C++ 实现]
```cpp
#include <bits/stdc++.h>
#define int long long 
using namespace std;
signed main(){
	ios::sync_with_stdio(false);cin.tie(0);
	int n;cin>>n;
	vector<int>a(n+1);
	vector<int>b(n+1);
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	for(int i=1;i<=n;i++){
		cin>>b[i];
	}
	int ans=0;
	for(int i=1;i<=n;i++) ans+=a[i];
	priority_queue<int>p,q;
	for(int i=1;i<=n;i++){
		if(i&1) p.push(b[i]-a[i]);
		else q.push(b[i]-a[i]);
	}
	while(!p.empty()&&!q.empty()){
		int x=p.top();p.pop();
		int y=q.top();q.pop();
		if(x+y<0) break;
		ans+=x+y;
	}
	cout<<ans<<'\n';
	return 0;
}
```
::::

---

