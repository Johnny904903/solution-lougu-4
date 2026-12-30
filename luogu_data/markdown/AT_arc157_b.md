# AT_arc157_b [ARC157B] XYYYX

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc157_b

## 题目描述

给定一个由 `X` 和 `Y` 组成、长度为 $N$ 的字符串 $S$。你可以选择 $K$ 个互不相同的位置，将选中的字符进行替换：如果是 `X`，则替换为 `Y`；如果是 `Y`，则替换为 `X`。请你求出经过替换后，字符串中相邻的 `Y` 组成的区间最多有多少对。

## 输入格式

输入以以下格式从标准输入给出。

> $N$ $K$ $S$

## 输出格式

输出经过替换后，字符串中相邻的 `Y` 组成的区间的最大个数。

## 样例

### 样例输入 #1

```text
5 1
XYXYX
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
5 4
XYXYX
```

### 样例输出 #2

```text
2
```

## 提示

## 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $0 \leq K \leq N$
- $S$ 是由 `X` 和 `Y` 组成的长度为 $N$ 的字符串。

## 样例解释 1

只能选择 $1$ 个字符。
- 选择第 $1$ 个字符，替换后字符串为 `YYXYX`，第 $1,2$ 个字符之间有 $1$ 处 `Y` 相邻。
- 选择第 $2$ 个字符，替换后字符串为 `XXXYX`，没有 `Y` 相邻的地方。
- 选择第 $3$ 个字符，替换后字符串为 `XYYYX`，第 $2,3$ 和 $3,4$ 个字符之间有 $2$ 处 `Y` 相邻。
- 选择第 $4$ 个字符，替换后字符串为 `XYXXX`，没有 `Y` 相邻的地方。
- 选择第 $5$ 个字符，替换后字符串为 `XYXYY`，第 $4,5$ 个字符之间有 $1$ 处 `Y` 相邻。
综上，最大值为 $2$。

## 样例解释 2

选择第 $1,2,3,5$ 个字符，得到 `YXYYY`，或者选择第 $1,3,4,5$ 个字符，得到 `YYYXY`，都是最优方案。
注意不能多次选择同一位置的字符。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_arc157_b [ARC157B] XYYYX

- 作者：Zilanyin（UID 2177352）
- 发布时间：2026-09-06 17:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kcn1dk2c

### $\texttt{Problem}$
有一个只包含 `X` 和 `Y` 的字符串。可以选择 $K$ 个位置，将其字母 `X` 变为 `Y`，变为 `X`。求最大的连续两个 `Y` 的对数。
### $\texttt{Solution}$
首先，既然 有贡献的是 `Y` 的个数，那么就优先考虑将 `X` 变为 `Y`。可以设 `X` 的个数为 $C$。接着根据 $C$ 分类讨论。

+ 当 $C$ 等于 $0$ 时，即没有 `X`，就替换边上的 $K$ 个 `Y`，答案为 $N-K-1$。
+ 当 $C$ 等于 $K$ 时，刚好将 $C$ 个 `X` 替换掉，答案为 $N-1$。
+ 当 $C$ 等于 $N$ 时，即没有 `Y`，就替换边上的 $K$ 个 `X`，答案为 $K-1$。
+ 当 $C$ 大于 $K$，直接选择 $K$ 个 `X` 替换即可，贪心解决。
+ 当 $C$ 小于 $K$，这是本题最难想的点。我们思考到，选择 $K$ 个点替换，不就等价于选择 $N-K$ 个点不替换吗？不替换，怎么用替换来表示呢？就是替换两次呗。所以我们想到，可以把整个字符串先替换一次，再找 $N-K$ 个字符替换，也是贪心。

::::info[贪心的正确性及具体的贪心做法]
本题为什么能用贪心呢？

我们想，现在的字符串有若干段 `X` 被插在 `Y` 中间，替换哪些 `X` 呢？很显然，替换哪些 `X` 能带来的贡献最大就替换它们。

那具体是哪些 `X` 呢？观察可知，替换两个 `Y` 中间的 $x$ 个 `X`，可以多获得 $x+1$ 的收益。

如果不把中间的 `X` 全部替换掉，那就只能获得替换 `X` 的个数这么多收益，显然比上文少了一个 $+1$。

于是我们就可以使用贪心，先求出所有的连续 `X` 段长度，然后将它们升序排序，争取替换多个整段，如果不能刚好用完，就加上剩余 `X` 的个数即可。
::::
时间复杂度：$O(N\log N)$，瓶颈在于排序。

### $\texttt{Code}$
```cpp
#include<bits/stdc++.h>
using namespace std;
int n, k, c, ans, lst;
vector<int> d;
string s;
int main() {
	ios::sync_with_stdio(false), cin.tie(0), cout.tie(0);
//	freopen("cpp.in","r",stdin);
//	freopen("cpp.out","w",stdout);
	cin >> n >> k >> s;
	s = ' ' + s;// 下标从 1 开始
	for (int i = 1; i <= n; i++) c += (s[i] == 'X');
	if (!k);
	else if (!c) ans = n - k - 1;
	else if (c == k) ans = n - 1;
	else if (c == n) ans = k - 1;
	else {
		if (c < k) {
			k = n - k;
			for (int i = 1; i <= n; i++) s[i] = 'X' + 'Y' - s[i];
		}//反转字符串
		for (int i = 1; i <= n; i++)
			if (s[i] == 'Y') {
				if (lst) d.push_back(i - lst - 1);
				lst = i;
			}//将每一段连续的 X 加入数组中
		sort(d.begin(), d.end());//升序排序
		for (auto u : d)
			if (k >= u) {
				ans += u + 1;
				k -= u;
			}//贪心
		ans += k;//加上剩余几个孔位
	}
	cout << ans << '\n';
	return 0;
}
```
### 后话
管理员大大大辛苦了。

~写题解不易，点个赞再走吧 QAQ。~

如有勘误，请指出 qwq。

---

### 题解 2：题解：AT_arc157_b [ARC157B] XYYYX

- 作者：_TwilightSnow_（UID 846041）
- 发布时间：2026-08-25 16:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jdhzq28a

来一个傻子做法。

设 $cx$ 表示字符 $X$ 出现的次数，然后开始分类讨论：

- 先处理掉全 $X$ 和全 $Y$ 的情况，这非常简单，不予赘述。
- 当 $cx = k$ 时，可以全变成 $Y$ 的序列，直接输出 $n - 1$ 即可。
- 当 $cx > k$ 时，无法将全部的 $X$ 变为 $Y$，发现此时序列被 $Y$ 切割成了许多个连续 $X$ 的序列。设一个序列的长度为 $l$，若其两端都有为 $Y$，那么翻转完它的贡献是 $l + 1$，如果翻转次数不够，或只有一段为 $Y$，那么产生的贡献就是 $l$（贴着那一个 $Y$ 翻即可）。发现中间的 $X$ 先翻转一定是更优的（两边都有 $Y$），所以先翻转中间的，中间的先翻长度小的，再翻转两边的即可（没有就不翻了）。
- 当 $cx < k$ 时，先将 $X$ 变成 $Y$，然后现在就变成了从原序列中选一些 $Y$ 翻转，相似的，设一段连续的 $Y$ 的长度为 $l$，如果在中间，全变为 $X$ 产生的贡献是 $-l-1$，否则是 $l$，那么只需把两端的先翻掉（没有就不翻），再翻中间，中间先翻长度大的即可（有剩余的也是类似的）。

那么剩余的就是代码问题了。

```
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define rep(i, s, t) for (int i = s; i <= (int)t; i++)
#define pre(i, s, t) for (int i = s; i >= (int)t; i--)
int n, k, cx, cnt, res;
string s;
vector<int> vec;
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n >> k >> s, s = ' ' + s;
	rep(i, 1, n) cx += (s[i] == 'X');
	if (cx == k) return cout << n - 1, 0;
	if (cx > k) {
		int st = 0, fg = 0;
		if (s[1] == 'Y') st = -1;
		rep(i, 1, n) if (s[i] == 'Y') fg = 1;
		if (!fg) return cout << max(0ll, k - 1), 0;
		rep(i, 1, n - 1) if (s[i] == s[i + 1] && s[i] == 'Y') res++;
		rep(i, 1, n) 
			if (s[i] == 'X') cnt++;
			else if (cnt) {
				if (st == 0) st = cnt;
				else vec.push_back(cnt);
				cnt = 0;
			}
		sort(begin(vec), end(vec));
		for (int x : vec) 
			if (k >= x) res += x + 1, k -= x;
			else res += k, k = 0;
		if (k) res += k;
		cout << max(0ll, res) << '\n';
	} else {
		int st = 0, ed = 0; k -= cx, res = n - 1;
		if (!cx) return cout << max(0ll, res - k), 0;
		if (s[1] == 'X') st = -1;
		rep(i, 1, n)
			if (s[i] == 'Y') cnt++;
			else if (cnt) {
				if (st == 0) st = cnt;
				else vec.push_back(cnt);
				cnt = 0;
			}
		if (cnt) {
			if (st == -1) st = cnt, ed = -1;
			else ed = cnt;
		} else ed = -1;
		sort(begin(vec), end(vec), greater<int>());
		if (st != -1) {
			if (k >= st) k -= st, res -= st;
			else res -= k, k = 0;
		}
		if (ed != -1) {
			if (k >= ed) k -= ed, res -= ed;
			else res -= k, k = 0;
		}
		for (int x : vec) 
			if (k >= x) res = res - x - 1, k -= x;
			else if (k) res = res - k - 1, k = 0;
		cout << res << '\n';
	}
	return 0;
}
```

后记：我们打 ACM 时候有人抄这一道题的题解，真搞不懂为啥这种傻子题也会有人抄题解。。。

---

### 题解 3：AT_arc157_b 题解

- 作者：I_like_magic（UID 778235）
- 发布时间：2024-12-31 16:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j4bh34p0

这道题其实不难。

首先我们简化问题。

用 $cnt_X$ 表示字符串中字符 `X` 的个数，  
如果 $k \le cnt_X$，那么我们显然要从字符串中找到 $k$ 个 `X`，并将它们变为 `Y`；  
如果 $k > cnt_X$，那么我们可以将问题变为：将字符串中每一位反转，再从新字符串中选取 $n - k$ 个 `X` 变为 `Y`。

然后再来解决问题。

---

下文相邻的一对 `Y` 代表两个 `Y` 之间只有 `X`，或什么字符都没有。

首先特判两种情况：

显而易见地，  
如果 $cnt_X = n$，那么直接输出 $k - 1$。  
如果 $cnt_X = 0$，那么直接输出 $n - k - 1$。  

接下来，我们发现，对于两个相邻的 `Y`，如果它们之间隔着 $a$ 个 `X`，那么，我们用掉 $a$ 次翻转就能对答案增加 $a + 1$ 的贡献。

举例：

对于 `YXXY`，原先这一段的答案为 $0$，翻转中间的 $2$ 个 `X`，答案变为 $3$。  
对于 `YXY`，原先这一段的答案为 $0$，翻转中间的 $1$ 个 `X`，答案变为 $2$。  
对于 `YY`，把原先这一段的答案**当作** $0$，翻转中间的 $0$ 个 `X`，答案变为 $1$。

可见，对于任意的间隔 $a$，全部翻转后都能对答案造成 $a + 1$ 的贡献。

因此，我们需要优先翻转间隔小的一段 `X`，以获得最多的翻转次数，让答案尽可能大。

扫一遍整个字符串，依次把相邻的两个 `Y` 之间的 `X` 数量记录下来，最后再从小到大排序。  
记得到的序列为 $A$，遍历这个序列，如果当前 $A_i \le k$，那么消耗 $A_i$ 次翻转机会，$k - A_i\to k$，并把 $Ans$ 增加 $A_i + 1$；如果 $A_i > k$，那么我们无法把一整段 `X` 翻转完，那么最优的一定是从左到右依次翻转，直到翻转次数用完，而每次对答案的贡献是 $1$，因此这种情况 $Ans$ 直接加 $k$。

如果遍历完了这个序列，$k$ 还有剩余，那么显而易见，答案也是直接加 $k$。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 200005; // 数据范围
int n, k; // n 代表字符串长度，k 代表翻转次数
string s; // s 为输入的字符串
int cntX; // 统计输入的字符串中 X 的个数
int ans; // 记录答案的变量，初值为 0
vector<int> dis; // 两个相邻 Y 之间 X 个数的序列
int main() {
    cin >> n >> k >> s; // 读入 n, k, s
    for(int i = 0; s[i]; i ++) { // 遍历整个字符串
        if(s[i] == 'X') cntX ++; // 统计 X 的个数 
    }
    if(cntX == 0) { // 特判 1
        printf("%d\n", max(n - k - 1, 0)); // 显而易见的答案
        return 0; // 直接退出程序
    }
    if(cntX == n) { // 特判 2
        printf("%d\n", max(k - 1, 0)); // 显而易见的答案
        return 0; // 直接退出程序
    }
    if(cntX < k) { // 翻转整个字符串，n - k to k
        k = n - k; // 翻转次数也要翻转
        for(int i = 0; s[i]; i ++) {
            s[i] = 'X' + 'Y' - s[i]; // 翻转 s[i]
        }
    }
    int lst = -1; // 表示上一个 Y 的位置
    for(int i = 0; s[i]; i ++) {
        if(s[i] == 'Y') {
            if(lst != -1) { // 特判第一个 Y
                dis.push_back(i - lst - 1); // 两个相邻的 Y 之间 X 的数量
            }
            lst = i; // 更新上一个 Y 的位置
        }
    }
    sort(dis.begin(), dis.end()); // 从小到大排序
    for(int i : dis) { // 遍历序列
        if(k >= i) {
            k -= i; // 使用 i 次翻转
            ans += 1 + i; // 对答案造成 i + 1 的贡献
        }
    }
    ans += k; // 使用剩下的 k 次翻转，对答案造成 k 的贡献
    printf("%d\n", ans); // 输出答案
    return 0;
}
```

---

### 题解 4：AT_arc157_b

- 作者：Eirikr_（UID 562423）
- 发布时间：2023-07-27 22:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ng7r2p08

# [ARC157B] XYYYX



## 题意

给定一个长为 $n$ 只包含 `X`，`Y` 的字符串 $S$，求翻转 $K$ 位后，子串 `YY` 最多的数量。

例如在 `YYYXYYXX` 中有 $3$ 个 `YY` 子串。

**分类讨论**

我们对操作数量 $K$ 进行分类讨论，记录 `X` 的数量为 $cnt_X$。

- $K≤cnt_X$

这种情况最优的策略当然是只把 `X` 翻转成 `Y`。接下来我们就要考虑选择哪些 `X` 了。

我们发现，在一般情况下，只要我们选择的 `X` 与 `Y` 相邻，那么将这个 `X` 修改为 `Y` 就会产生 $1$ 的贡献。但是特别地，如果这个 `X` 的前后都是 `Y`，那么可以产生 $2$ 的贡献！

意味着我们最差时每次操作产生 $1$ 的贡献。如果我们将一串 `X` 全都变成 `Y`，会得到额外的 $1$ 的贡献。

所以我们把所有连续的 `X` 串预处理出来，优先将短的 `X` 串变成 `Y` 。当处理到操作数量不够时，我们任意选择与 `Y` 相邻的 `X` 即可。

但注意，如果连续的 `X` 串处于开头或者结尾，那么不会产生额外的贡献。所以我们将这种串的优先级放在最后。

- $K>cnt_X$

这种情况意味着我们可以先把整个字符串变成只有 `Y` 字符，然后从中挑选 $K-cnt_X$ 个 `Y` 变成 `X`。很显然，我们在字符串开头或者结尾选择 $K-cnt_X$ 个连续的 `Y` 变成 `X` 即可。

——咦？好像不对哦！题目要求我们每次修改的位置都不同，当我们将所有的 `X` 都修改为 `Y` 后，可供修改的位置只有原来的 `Y` 的位置了。所以我们还需要继续考虑将 `Y` 修改为 `X` 的负贡献。

如果我们将两个 `Y` 之间的 `Y` 修改为 `X` 会有 $-2$ 的贡献，否则会有 $-1$ 的贡献。因此每次开始修改新的一串连续的 `Y`（这里的一串指的是原字符串中）时，会马上产生额外的 $-1$ 的贡献。因此我们尽可能让修改连续起来。这样的话连续修改一段只会额外产生 $-1$ 的贡献。特别的，如果修改的子串位于字符串开头或者结尾，那么不会产生额外的负贡献！（也就是产生的负贡献等于修改长度）所以我们优先修改首尾（如果可行的话）。

**边界处理&&排序**

前面已经说了，将 `X` 修改为 `Y` 时，边界优先级最低。将 `Y` 修改为 `X` 时，边界优先级最高。

在排序时，对于 `X` 串，短的优先。对于 `Y` 串，长的优先。

## Code


**StdCode**

```C++
#include<bits/stdc++.h>
#define ll long long
#define db double
#define rtn return
#define i1n int i=1;i<=n;i++
#define in1 int i=n;i>=1;i--
using namespace std;

const int N=1e6+5;
const int M=1e5;
const int Mod=1e5;
const int INF=1e5;

inline int read(){int f=1;int x=0;char c=getchar();while(c<'0'||c>'9'){if(c=='-'){f=-f;}c=getchar();}while(c>='0'&&c<='9'){x=(x<<1)+(x<<3)+(c^48);c=getchar();}return x*f;}

int n,k;
char a[N];
int cnty, cntx,pos[N],len[N],ans;

signed main(){
	n = read();
	k = read();
	for(int i = 1 ; i <= n ;++i){
		cin >> a[i];
		if(a[i] == 'Y')pos[++cnty] = i;
		else cntx++;
	} 
	if(k > cntx){
		cntx = 0;
		cnty = 0;
		for(int i = 1 ; i <= n ;++i){
			a[i] = (a[i] == 'X') ? 'Y' : 'X'; 
		}
		for(int i = 1 ; i <= n ;++i){
			if(a[i] == 'Y')	pos[++cnty] = i;
			else ++cntx;
		}
		k = n - k;
	}
	if(cntx == n)
    {
    	cout<<max(0 , k - 1)<<endl;//注意此处取max
    	return 0;
    }
	for (int i = 2; i <= cnty; ++i) len[pos[i] - pos[i - 1] - 1] ++;
	for(int i = 1 ; i <= n && k ;++i){
		while(len[i] && k){
			if (i <= k) 
    			ans += i + 1, k -= i, len[i] --;
    		else 
    			ans += k , k = 0;
		}
	}
	ans += k;
	for(int i = 2 ; i <= cnty ;++i){
		if(pos[i] - pos[i - 1] == 1)++ans;
	}
	cout<<ans<<endl;
	return 0;
} 
```

---

### 题解 5：ARC157B 题解

- 作者：Pretharp（UID 612663）
- 发布时间：2023-07-18 16:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/teirdzu4

不妨先分类讨论，如果原字符串中的 $\texttt{x}$ 的数量等于 $K$，答案显然为 $n - 1$。

如果原字符串中 $\texttt{X}$ 的数量小于 $K$：

- 首先，我们发现将任意一个 $\texttt{X}$ 改为 $\texttt{Y}$ 会对答案产生以下影响：
  - 不产生影响，即当前被修改为 $\texttt{Y}$ 的 $\texttt{X}$ 前后都是 $\texttt{X}$；
  - 使答案增加 $1$，即当前被修改为 $\texttt{Y}$ 的 $\texttt{X}$ 只有前面或只有后面是 $\texttt{Y}$；
  - 使答案增加 $2$，即当前被修改为 $\texttt{Y}$ 的 $\texttt{X}$ 前后都是 $\texttt{Y}$。

- 因此，我们可以将每一段极长的连续 $\texttt{X}$ 预处理出来，优先将所有长度只有 $1$ 的连续 $\texttt{X}$ 修改为 $\texttt{Y}$，之后再将所有长度为 $2$ 的连续 $\texttt{X}$ 修改为 $\texttt{Y}$，以此类推。

如果 $\texttt{X}$ 的数量大于 $K$：

- 考虑到每一次将 $\texttt{Y}$ 修改为 $\texttt{X}$ 都不会使答案更优，因此，我们要尽量减少将 $\texttt{Y}$ 修改为 $\texttt{X}$ 的次数，所以我们先将所有的 $\texttt{X}$ 改为 $\texttt{Y}$。

- 类似于上一种情况，不难发现每一次将 $\texttt{Y}$ 修改为 $\texttt{X}$ 会对答案产生影响：
  - 使答案减少 $2$，即当前被修改为 $\texttt{X}$ 的 $\texttt{Y}$ 前后都是 $\texttt{Y}$；
  - 使答案减少 $1$，即当前被修改为 $\texttt{X}$ 的 $\texttt{Y}$ 只有前面或只有后面是 $\texttt{X}$；
  - 不产生影响，即当前被修改为 $\texttt{X}$ 的 $\texttt{Y}$ 前后都是 $\texttt{X}$。
  
- 因此，我们将所有 $\texttt{X}$ 修改为 $\texttt{Y}$ 后将每一个还可以修改的连续极长 $\texttt{Y}$ 子序列处理出来（也就是原本就是 $\texttt{Y}$），优先将长度最大的子序列中的所有字母修改为 $\texttt{X}$，再将次长的修改为 $\texttt{X}$，以此类推。

代码实现时，注意当前区间位于边界需要特殊处理。

---

### 题解 6：arc157b

- 作者：I_am_sb___（UID 753009）
- 发布时间：2023-08-03 15:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wt12vmom

~~相信这题最大问题应该是翻译出错的问题罢~~

在解决了翻译问题题之后，可以发现这题的思路非常的明显：一定希望字符 $Y$ 可以尽量在一起。换言之，就是在 $Y$ 的个数相同时，其越集中对答案的贡献越大。这是个很显然的结论，所以当得出这个结论之后，应该考虑怎样换可以使得 $Y$ 尽可能的集中，显然，从 $Y$ 的连通块间隔最小到大开始转换可以使得 $Y$ 的连通块个数最少。所以就得出了转换 $X$ 的思路：从 $X$ 的连通块从小往大来换（两边的最后换）。

现在来考虑 $K$ 大于 $X$ 的个数的情况，由于上文中论述的“$Y$ 要尽量连在一起才会使答案变得尽量大”的这个结论，由此得出转换 $Y$ 的思路（先考虑换两边的 $Y$），从大往小换 $Y$ 的连通块。可以发现这个换法和之前 $X$ 的换法是刚好反过来的

---

