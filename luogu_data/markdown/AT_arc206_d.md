# AT_arc206_d [ARC206D] LIS ∩ LDS

- 难度：提高+/省选−（difficulty=4）
- 标签：搜索, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc206_d

## 题目描述

对于 $ (1,\ldots,N) $ 的一个排列 $ P=(P_1,\ldots,P_N) $，满足下列条件的元素称为好元素：

- 该元素可以同时被包含在 $ P $ 的最长上升子序列和最长下降子序列中。

给定整数 $ N $ 和 $ K $。请判断是否存在一个 $(1,\ldots,N)$ 的排列 $ P $，使得恰好有 $ K $ 个好元素。如果存在，请构造一个。

对于 $ T $ 组测试数据，输出每组的答案。

## 输入格式

输入从标准输入读入，格式如下：

> $ T $  
> $\mathrm{case}_1$  
> $\vdots$  
> $\mathrm{case}_T $

每组测试数据输入两行，格式为：

> $ N $   $ K $

## 输出格式

输出 $ T $ 行。

对于第 $ i $ 行，如果不存在满足条件的排列，输出 `-1`。如果存在，请输出其中一个排列，格式为：

> $ P_1 $   $ \ldots $   $ P_N $

如果存在多个满足条件的解，输出任意一个均可。

## 样例

### 样例输入 #1

```text
3
1 0
7 2
2 1
```

### 样例输出 #1

```text
-1
7 4 6 2 3 1 5
-1
```

## 提示

### 样例解释 1

在第 2 组测试数据中，$ P_4=2 $ 和 $ P_5=3 $ 是好元素。

实际上，$(2,3,5)$ 是 $ P $ 的一个最长上升子序列。同时，$(7,6,2,1)$ 和 $(7,6,3,1)$ 是 $ P $ 的最长下降子序列。

因此，在该输出样例中，$ 2 $ 和 $ 3 $ 是好元素。其余元素不是好元素，所以该输出满足条件。

在第 1 组和第 3 组测试数据中，不存在满足条件的排列，因此输出 `-1`。

### 数据范围

- 所有输入值均为整数。
- $ 1 \leq T \leq 2\times 10^5 $
- $ 1 \leq N \leq 2\times 10^5 $
- $ 0 \leq K \leq N $
- 所有测试数据中 $ N $ 的总和不超过 $ 2\times 10^5 $。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_arc206_d [ARC206D] LIS ∩ LDS

- 作者：elsc（UID 750618）
- 发布时间：2025-11-13 20:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ziyn55sy

$k \ge 1$ 时可以先把最大的 $k$ 个数升序塞进去，再把剩下的数降序排列。例如 $n = 7$，$k = 3$ 时可以构造 $[5\ 6\ 7\ 4\ 3\ 2\ 1]$，这是容易的。 但 $k \le 1$ 时怎么做？

考虑到如果能先构造一个小数据满足条件，那么把剩下更大的数全部升序排到序列尾部肯定是可以的。因为这样构造 LDS 不变，那么 LIS 和 LDS 的交集肯定也不变（题目名原来是这个意思？）。

但怎么找小数据？尝试瞪眼但是失败了，老实去打表吧。直接枚举全排列然后对每一个位置看它是不是好元素。$n^2$ dp 时钦定必须经过之即可。

::::info[打表代码]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define L(i, j, k) for(int i = (j), _e = (k); i <= _e; ++i)
#define R(i, j, k) for(int i = (j), _e = (k); i >= _e; --i)
#define db(...) fprintf(stderr, __VA_ARGS__)
typedef long long ll; typedef pair<int, int> pii;

constexpr int N = 25;
int n;
int a[N];
int b[N];

int f[N];
int LIS(int n, const int a[]) {
    L(i, 0, n) f[i] = 0;
    L(i, 1, n) { f[i] = 1; R(j, i - 1, 1) if (a[j] < a[i]) f[i] = max(f[i], f[j] +1); }
    return *max_element(f +1, f +n +1);
}
int LISk(int n, const int a[], int k) {
    L(i, 0, n) f[i] = 0;
    L(i, 1, k) { f[i] = 1; R(j, i - 1, 1) if (a[j] < a[i]) f[i] = max(f[i], f[j] +1); }
    L(i, k + 1, n) { if (a[i] > a[k]) R(j, i - 1, k) if (a[i] > a[j]) f[i] = max(f[i], f[j] + 1); }
    return *max_element(f + k, f +n + 1);
}
int LDS(int n, const int a[]) {
    L(i, 0, n) f[i] = 0;
    L(i, 1, n) { f[i] = 1; R(j, i - 1, 1) if (a[j] > a[i]) f[i] = max(f[i], f[j] +1); }
    return *max_element(f +1, f +n +1);
}
int LDSk(int n, const int a[], int k) {
    L(i, 0, n) f[i] = 0;
    L(i, 1, k) { f[i] = 1; R(j, i - 1, 1) if (a[j] > a[i]) f[i] = max(f[i], f[j] +1); }
    L(i, k + 1, n) { if (a[i] < a[k]) R(j, i - 1, k) if (a[i] < a[j]) f[i] = max(f[i], f[j] + 1); }
    return *max_element(f + k, f +n + 1);
}
int pd() {
    int t1 = LIS(n, a);
    int t2 = LDS(n, a);
    int ans = 0;
    L(k, 1, n) {
        if (t1 == LISk(n, a, k) && t2 == LDSk(n, a, k)) ++ans;
    }
    return ans;
}

int main() {
    ios::sync_with_stdio(false); cin.tie(0);
    cin >> n; L(i, 1, n) a[i] = i;

    do {
        if (pd() == 1) {
            L(i, 1, n) cout << a[i] << ' ';
            cout << '\n';
        }
    } while (next_permutation(a + 1, a + n + 1));
}
```
::::

打表出来发现对于 $k = 1$，$n$ 最小为 $5$ 有解 $[2\ 5\ 3\ 1\ 4]$（不算 $n=1$）；$k = 0$ 时 $n$ 最小为 $8$ 有解 $[3\ 4\ 8\ 7\ 2\ 1\ 5\ 6]$。

按上述方法输出即可，记得特判 $n = k = 1$ 的 conner case。

::::success[题目代码]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define L(i, j, k) for(int i = (j), _e = (k); i <= _e; ++i)
#define R(i, j, k) for(int i = (j), _e = (k); i >= _e; --i)
#define db(...) fprintf(stderr, __VA_ARGS__)
typedef long long ll; typedef pair<int, int> pii;

constexpr int N = 2e5 + 5;
int n, k;

int main() {
    ios::sync_with_stdio(false); cin.tie(0);
    int t; cin >> t;
    while (t--) {
        cin >> n >> k;
        if (k == 0) {
            if (n < 8) cout << "-1\n";
            else {
                cout << "3 4 8 7 2 1 5 6";
                L(i, 9, n) cout << ' ' << i;
                cout << '\n';
            }
        } else if (k == 1) {
            if (n == 1) cout << "1\n";
            else if (n < 5) cout << "-1\n";
            else {
                cout << "2 5 3 1 4";
                L(i, 6, n) cout << ' ' << i;
                cout << '\n';
            }
        } else {
            L(i, 1, k) cout << n - k + i << ' ';
            L(i, 1, n - k) cout << n - k - i + 1 << ' ';
            cout << '\n';
        }
    }
}

```
::::

---

### 题解 2：题解：AT_arc206_d [ARC206D] LIS ∩ LDS

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-01-20 18:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/f4td90fo

赛时拼了老命，WA 了 $5$ 发，终于临结束把这题给踩出来了！

分类讨论：

- 如果 $k \geq 2$，把 $1,\cdots,n$ 写下来，翻转后 $k$ 个，完工！

- $k=1$：根据 $n$ 的奇偶分讨。
  - $n$ 是奇数：$n=1$ 直接输出`1`，否则：`n-1 1 3 5 ... n - 2 n n-3 n-5 ... 4 2`。
  - $n$ 是偶数：$n \lt 6$ 时答案不存在，否则：`n n-2 1 3 5 ... n-3 n-1 n-4 n-6 n-8 ... 2`。

- $k=0$：
  - $n \lt 8$：无解。
  - $n \geq 8$：`1 2 3 ... n-7 n-8 n-5 n-4 n n-1 n-6 n-7 n-3 n-2`，后 $8$ 个数是以特殊顺序排列的，前面的数则升序。

以上规律均为打表总结。

代码（在做不出来就掉很多 rating 的危急情况下写的，所以比较乱，还和讲得有点不一样，见谅）：

```cpp
// Copyright (C) 2012-2025 zyx2012.
#define debug(...) nullptr
#define stdlib(...) nullptr
#define streamdebug(...) nullptr
#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
typedef long long i64;
typedef unsigned long long u64;
typedef unsigned u32;
typedef __int128 i128;
typedef unsigned __int128 u128;
typedef float f32;
typedef double f64;
typedef long double f80;
typedef __float128 f128;
constexpr int m99 = 998244353;
constexpr int m17 = 1e9 + 7;
mt19937 mrand(random_device{}());
inline int rnd(int l,int r){return uniform_int_distribution<int>(l,r)(mrand);}
#define rndshuffle(bg,en) shuffle(bg,en,mrand)
int main (){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;
	cin >> T;
	for (;T--;)
	[&](){
	int n,k;
	cin >> n >> k;
	if (n == k){
		for (int i = n;i;i--)
			cout << i << ' ';
		return 0;
	}
	if (n & 1&&k == 1&&n > 3){
		cout << n - 1 << ' ';
		for (int i = 1;i <= n;i += 2)
			cout << i << ' ';
		for (int i = n - 3;i;i -= 2)
			cout << i << ' ';
		return 0;
	}
	if (n == 8&&!k){
		cout << "3 4 8 7 2 1 5 6";
		return 0;
	}
	if (!k&&n > 8){
		for (int i = 1;i <= n - 8;i++)
			cout << i << ' ';
		cout << n - 5 << ' ' << n - 4 << ' ' << n << ' ' << n - 1 << ' ' << n - 6 << ' ' << n - 7 << ' ' << n - 3 << ' ' << n - 2 << '\n';
		return 0;
	}
	if (k == 1&&n > 4){
		cout << n << ' ' << n - 2 << ' ';
		for (int i = 1;i < n;i += 2)
			cout << i << ' ';
		for (int i = n - 4;i;i -= 2)
			cout << i << ' ';
		return 0;
	}
	if (k < 2)
		return cout << "-1",0;
	vector<int> a;
	for (int i = 1;i <= n;i++)
		a.push_back(i);
	reverse(a.end() - k,a.end());
	for (auto i:a)
		cout << i << ' ';
	return 0;
	}(),cout << '\n';
}
```

---

### 题解 3：AT_arc206_d [ARC206D] LIS ∩ LDS

- 作者：tooolazy（UID 1033727）
- 发布时间：2025-11-13 18:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i54j1rhq

我恨你 lzl，这什么【数据删除】题。

---

$k\ge 2$ 的时候非常好构造，只要掏出随便连续的 $k$ 个数，然后反转一下就好了。

e.g. `6 2` 可以 `1 2 [4 3] 5 6`，`8 3` 可以 `[3 2 1] 4 5 6 7 8`，`5 4` 可以 `[4 3 2 1] 5`，`3 3` 可以 `[3 2 1]`。

$k=1$ 就很恶心了，观察力过弱的我找了很久才找到了 `abcde => becad` 这个 pattern。

即：当 $n<5$ 时无解，否则将这个 pattern 拍到随便连续 $5$ 个数上就对了。

e.g. `7 1` 可以 `1 [3 6 4 2 5] 7`，`6 1` 可以 `[2 5 3 1 4] 6`。

$k=0$ 也是一样恶心，我们考虑 `[12][34][56][78]`，给他调调整整变成 `[34][87][21][56]`，也是类似的把这个 pattern 随便拍哪里就好了。

~~我才不会告诉你我找很久是因为我暴搜写挂了好几次~~，假如在考场上我绝对想不到其它方法，也不会愿意去选择其它方法。

---

哦忘记说了，最阴的是 $k=1$ 的时候 $n=1$ 要特判。

---

### 题解 4：题解：AT_arc206_d [ARC206D] LIS ∩ LDS

- 作者：jianghz（UID 928326）
- 发布时间：2025-10-04 16:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tosi8qf8

找规律题，可以使用暴力方法找规律。

注意，本篇题解不是来解决这道题的，而是告诉你如何解决这道题。

考虑维护两个 `vector` 数组，表示以 $i$ 为末尾的最长上升/下降子序列的上一个元素是什么。然后把所有可能的，最长上升/下降子序列的元素分别放到两个集合里，然后同时往一个集合里放，看有多少重复的。

给出暴力代码，可以用来找规律。

```cpp
#include <bits/stdc++.h>
using ll = long long;
int f[105], g[105], a[105];
std::vector < int > v[105];
std::set < int > s, s1, s2;
void dfs(int x, std::set < int > &s)
{
    s.insert(x);
    for (int y : v[x])
        if (y != x)
            dfs(y, s);
}

void print()
{
    for (int i = 1; i <= 8; i++)
        for (int j = 0; j < v[i].size(); j++)
            std::cout << v[i][j] << " \n"[j == v[i].size() - 1];
}
int main()
{
    for (int t = 1; t <= 10; t++){
        std::iota(a + 1, a + t + 1, 1);
        do{
            s.clear();
            s1.clear();
            s2.clear();
            for (int i = 1; i <= t; i++){
                v[i].clear();
                v[i].push_back(i);
            }
            std::fill(f + 1, f + t + 1, 1);
            for (int j = 2; j <= t; j++)
                for (int k = j - 1; k >= 1; k--)
                    if (a[k] < a[j])
                        if (f[j] <= f[k] + 1){
                            if (f[j] < f[k] + 1)
                                v[j].clear();
                            f[j] = f[k] + 1;
                            v[j].push_back(k);
                        }
            int max = 0;
            for (int i = 1; i <= t; i++)
                max = std::max(max, f[i]);
            
            for (int i = 1; i <= t; i++){
                if (f[i] == max)
                    dfs(i, s1);
            }
            std::fill(f + 1, f + t + 1, 1);
            for (int i = 1; i <= t; i++){
                v[i].clear();
                v[i].push_back(i);
            }
            for (int j = 2; j <= t; j++)
                for (int k = j - 1; k >= 1; k--)
                    if (a[k] > a[j])
                        if (f[j] <= f[k] + 1){
                            if (f[j] < f[k] + 1)
                                v[j].clear();
                            f[j] = f[k] + 1;
                            v[j].push_back(k);
                        }
            max = 0;
            for (int i = 1; i <= t; i++)
                max = std::max(max, f[i]);
            
            for (int i = 1; i <= t; i++){
                if (f[i] == max)
                    dfs(i, s2);
            }
            int cnt = 0;
            for (auto it : s1)
                s.insert(it);
            for (auto it : s2){
                int t = s.size();
                s.insert(it);
                if (s.size() == t)
                    cnt++;
            }
            if (cnt == /*这里是元素个数*/){
                for (int i = 1; i <= t; i++)
                    std::cout << a[i] << " \n"[i == t];
            }
        }while (std::next_permutation(a + 1, a + t + 1));
        std::cout << "n = " << t << "complete\n";
    }
}
```

---

### 题解 5：题解：AT_arc206_d [ARC206D] LIS ∩ LDS

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2025-10-02 10:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hp0t4thy

神秘构造题。

考虑我们需要清晰地构造出 LIS 和 LDS 的位置。不妨假设在基本都属于 LIS 的序列中构造 $k$ 个数 $\in$ LDS。

如果 LIS $=n$，显然每个数自己构成 LDS，$k=n$。

否则令前 $n-1$ 个数为 LIS，其中 $k$ 个和第 $n$ 个数构成 LDS，易得第 $n$ 个数为 $n-k$。当然 $k>1$ 时很简单的构造有很多。

考虑上面的构造，盲猜 $k=0$ 无解，~~交一发，然后你 WA 的一声哭了出来。~~ 发现上面构造 $k=1$ 有问题，因为下标 $1,2,...,n-1$ 和 $1,...,n-3,n-2,n$ 都是 LIS，得到 $k=2$。

发现 $k<2$ 硬构造困难，考虑常见（？）套路，数学归纳。

对于构造 $(n,k)$，考虑归纳到 $(n+1,k)$。直接把 $n+1$ 拼接到 $(n,k)$ 末尾，显然 $n+1$ 不可能构成长度 $>1$ 的 DS。只要 $(n,k)$ 的 LDS $>1$，即它单调上升，那么拼接的 $n+1$ 不属于 LDS，也就不做贡献。因为 $k<2$，只要不从 $(1,1)$ 归纳，LDS $>1$ 的条件都满足。

于是，我们只需要找到最小的满足 $k=0$ 或 $k=1$ 的构造即可。~~数竞生考虑的就多了，而我们 OIers 只需要爆搜就行了。~~

爆搜结果：

$k=1:n=5,p=(2,5,3,1,4)$，需要特判 $n=1$。

$k=0:n=8,p=(3,4,8,7,2,1,5,6)$。

不像人能直接构造的，因此归纳和爆搜基本是必须的。

---

### 题解 6：AT_arc206_d

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2025-09-22 20:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o4of0sa1

挺有意思的一道题。

考虑构造如下：
若 $k\ge 2$，那么 $p=(1,2,\dots,n-k,n,n-1,\dots,n-k+1)$ 就可以了。一眼 LIS 长度为 $n-k+1$，而且可以覆盖每个数，而 LDS 是 $(n,n-1,\dots,n-k+1)$ 共 $k$ 个，显然满足。

那么 $0\le k\le 1$ 怎么做呢？我一开始以为只有 $n=1$ 且 $k=1$ 是有解的，但是我既然能这么说就说明这肯定是错的，考虑对拍。于是发现了以下答案：

$k=1$：\
$({\color{red}2,5,3,1,4})$\
$(1,{\color{red}3,6,4,2,5})$\
$(1,2,{\color{red}4,7,5,3,6})$

$k=0$：\
$({\color{red}3,4,8,7,2,1,5,6})$\
$(1,{\color{red}4,5,9,8,3,2,6,7})$\
$(1,2,{\color{red}5,6,10,9,4,3,7,8})$

直接秒出代码：

```cpp
void solve(){
	int n,k;
	cin>>n>>k;
	if(k==0){
		if(n<8)cout<<-1<<endl;
		else{
			vector<int>tmp={3,4,8,7,2,1,5,6};
			for(int i=0;i<n-8;i++)cout<<i+1<<' ';
			for(int i=0;i<8;i++)cout<<tmp[i]+n-8<<' ';
			cout<<endl;
		}
	}
	else if(k==1){
		vector<int>tmp={2,5,3,1,4};
		if(n==1)cout<<1<<endl;
		else if(n<5)cout<<-1<<endl;
		else{
			for(int i=0;i<n-5;i++)cout<<i+1<<' ';
			for(int i=0;i<5;i++)cout<<tmp[i]+n-5<<' ';
			cout<<endl;
		}
	}
	else{
		for(int i=0;i<n-k;i++)cout<<i+1<<' ';
		for(int i=n-k;i<n;i++)cout<<2*n-k-i<<' ';
		cout<<endl;
	}
}
```

不会有人想要对拍用的暴力代码吧？放个 AI 写的：

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>

using namespace std;

int computeLIS(const vector<int>& arr) {
    int n = arr.size();
    vector<int> lis(n, 1);
    for (int i = 1; i < n; ++i) {
        for (int j = 0; j < i; ++j) {
            if (arr[i] > arr[j] && lis[i] < lis[j] + 1) {
                lis[i] = lis[j] + 1;
            }
        }
    }
    int max_len = 0;
    for (int len : lis) {
        max_len = max(max_len, len);
    }
    return max_len;
}

int computeLDS(const vector<int>& arr) {
    int n = arr.size();
    vector<int> lds(n, 1);
    for (int i = 1; i < n; ++i) {
        for (int j = 0; j < i; ++j) {
            if (arr[i] < arr[j] && lds[i] < lds[j] + 1) {
                lds[i] = lds[j] + 1;
            }
        }
    }
    int max_len = 0;
    for (int len : lds) {
        max_len = max(max_len, len);
    }
    return max_len;
}

bool inSomeLIS(const vector<int>& arr, int x, int max_len) {
    int n = arr.size();
    int pos = -1;
    for (int i = 0; i < n; ++i) {
        if (arr[i] == x) {
            pos = i;
            break;
        }
    }
    if (pos == -1) return false;
    
    vector<int> left(n, 1);
    for (int i = 0; i <= pos; ++i) {
        for (int j = 0; j < i; ++j) {
            if (arr[i] > arr[j] && left[i] < left[j] + 1) {
                left[i] = left[j] + 1;
            }
        }
    }
    
    vector<int> right(n, 1);
    for (int i = n - 1; i >= pos; --i) {
        for (int j = n - 1; j > i; --j) {
            if (arr[i] < arr[j] && right[i] < right[j] + 1) {
                right[i] = right[j] + 1;
            }
        }
    }
    
    return left[pos] + right[pos] - 1 == max_len;
}
bool inSomeLDS(const vector<int>& arr, int x, int max_len) {
    int n = arr.size();
    int pos = -1;
    for (int i = 0; i < n; ++i) {
        if (arr[i] == x) {
            pos = i;
            break;
        }
    }
    if (pos == -1) return false;
    
    vector<int> left(n, 1);
    for (int i = 0; i <= pos; ++i) {
        for (int j = 0; j < i; ++j) {
            if (arr[i] < arr[j] && left[i] < left[j] + 1) {
                left[i] = left[j] + 1;
            }
        }
    }
    
    vector<int> right(n, 1);
    for (int i = n - 1; i >= pos; --i) {
        for (int j = n - 1; j > i; --j) {
            if (arr[i] > arr[j] && right[i] < right[j] + 1) {
                right[i] = right[j] + 1;
            }
        }
    }
    return left[pos] + right[pos] - 1 == max_len;
}

int countGoodElements(const vector<int>& perm) {
    int n = perm.size();
    int lis_len = computeLIS(perm);
    int lds_len = computeLDS(perm);
    
    int count = 0;
    for (int x : perm) {
        bool in_lis = inSomeLIS(perm, x, lis_len);
        bool in_lds = inSomeLDS(perm, x, lds_len);
        if (in_lis && in_lds) {
            count++;
        }
    }
    return count;
}

vector<int> findPermutation(int N, int K) {
    vector<int> perm(N);
    for (int i = 0; i < N; ++i) {
        perm[i] = i + 1;
    }
    do {
        int good_count = countGoodElements(perm);
        if (good_count == K) {
            return perm;
        }
    } while (next_permutation(perm.begin(), perm.end()));
    return {-1};
}

int main() {
    int T;
    cin >> T;
    
    while (T--) {
        int N, K;
        cin >> N >> K;
        if (N > 10) {
            continue;
        }
        if (N == 1) {
            if (K == 1) cout << "1\n";
            else cout << "-1\n";
            continue;
        }
        if (N == 2) {
            if (K == 2) cout << "1 2\n";
            else cout << "-1\n";
            continue;
        }
        
        vector<int> result = findPermutation(N, K);
        
        for (int num : result) {
            cout << num << " ";
        }
        cout << "\n";
    }
    
    return 0;
}
    
```

ps：\
刚刚发现了更简单的构造：（$k=0$ 的同理）\
$({\color{red}2,5,3,1,4})$\
$({\color{red}2,5,3,1,4},6)$\
$({\color{red}2,5,3,1,4},6,7)$

---

