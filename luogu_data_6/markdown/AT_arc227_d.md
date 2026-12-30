# AT_arc227_d [ARC227D] Median of Binary Strings

- 难度：省选/NOI−（difficulty=6）
- 标签：Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc227_d

## 题目描述

给定 $N$ 个长度为 $M$ 的字符串 $S_1, S_2, \ldots, S_N$，其中每个字符串均由字符 `0` 和 `1` 组成。

起初，$S_1, S_2, \ldots, S_N$ 都被写在黑板上。

你可以进行以下操作任意次（也可以一次都不进行）：

- 从黑板上已经写着的字符串中任选三个字符串（允许选择同一个字符串多次），记为 $A, B, C$。在黑板上新写一个长度为 $M$ 的字符串 $D$，满足：
    - 对于每一位 $i = 1, 2, \ldots, M$，记 $A_i, B_i, C_i, D_i$ 为 $A, B, C, D$ 的第 $i$ 个字符，则 $D_i$ 必须等于 $A_i, B_i, C_i$ 中至少两个字符。

现给出 $Q$ 个字符串 $T_1, T_2, \ldots, T_Q$。对于每一个 $i = 1, 2, \ldots, Q$，判断是否可以通过上述操作使 $T_i$ 被写在黑板上。

## 输入格式

输入按如下格式从标准输入给出：

> $N$ $M$ $Q$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$  
> $T_1$  
> $T_2$  
> $\vdots$  
> $T_Q$

## 输出格式

输出 $Q$ 行。第 $i$ 行若能将 $T_i$ 写在黑板上，输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
3 3 2
000
011
101
000
001
```

### 样例输出 #1

```text
Yes
Yes
```

### 样例输入 #2

```text
2 1 2
0
0
0
1
```

### 样例输出 #2

```text
Yes
No
```

## 提示

### 样例解释 1

$T_1$ 一开始就在黑板上。

$T_2$ 是 `001`。如果选择 `000`、`011`、`101` 进行操作，则可以新写出 `001`。

### 样例解释 2

最初写在黑板上的字符串都是 `0`，通过操作得到的新字符串只能是 `0`。因此，不可能使 `1` 被写在黑板上。

### 约束条件

- $1 \leq N \leq 500$
- $1 \leq M \leq 500$
- $1 \leq Q \leq 500$
- $S_i$ 为长度为 $M$ 的、仅包含 `0` 和 `1` 的字符串。$(1 \leq i \leq N)$
- $T_i$ 为长度为 $M$ 的、仅包含 `0` 和 `1` 的字符串。$(1 \leq i \leq Q)$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT_arc227_d Median of Binary Strings 题解

- 作者：zrl123456（UID 1115784）
- 发布时间：2026-08-17 11:29
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/6ip4g9c4

:::::info[闲话]
atc 求求你那帮出题人别出猜猜乐了。
:::::
:::::success[Hint 1]
观察数据范围猜测时间复杂度，考察必要条件。
:::::
#### 对应 Hint 1：
我们观察数据范围猜测时间复杂度，我们猜测这个题是三次方的，我们考虑考察必要条件。

我们容易发现若某个 $t_i$ 的某一位是 $\texttt1$ 而所有 $s_i$ 的这一位都是 $\texttt0$，那么这个 $t_i$ 就是无解的，但是这个必要条件看起来不太充要，我们考虑继续观察。

我们考虑到时间复杂度是三次方的，我们不妨考察一下二元的关系，我们考察一下某个 $t_i$ 的两个下标 $i_1,i_2$，我们猜测必须要存在 $s_i$ 使得 $i_1,i_2$ 两个下标上的字符都和 $t_i$ 相同，我们考虑证明这一点。

我们不失一般性地假设两个下标为一开始的两个下标，不失一般性地假设为两个 $\texttt0$，那么要使得第一位变成 $\texttt0$ 我们必须在合并时选择两个 $\texttt{01}$ 开头的串，那么第二位一定会变成 $\texttt1$，这样我们就证明完毕这是必要的了。

我们大胆猜测这是充要的，考虑证明。

我们考虑将其扩展到三个下标，我们考虑到若我们需要合成由 $abc$ 开头的字符串，根据上面的要求我们可以得到一个 $abx$ 开头的、一个 $ayc$ 开头的和一个 $zbc$ 开头的，对这三个进行一次操作即可。

对于更多下标也是类似的递推方式。

这样我们就做完了这道题。  
时间复杂度为 $\Theta((n+q)m^2)$，空间复杂度为 $\Theta(m^2)$。  

:::::success[code]
```cpp
#include<bits/stdc++.h>
#define inl inline
#define int long long
#define lll __int128
#define fst ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define rep(i,x,y) for(int i=x;i<=(y);++i) 
#define per(i,x,y) for(int i=x;i>=(y);--i)
#define rpr(i,x,y,z) for(int i=x;i<=(y);i+=z)
#define epe(i,x,y,z) for(int i=x;i>=(y);i-=z)
#define repe(i,x,y) for(i=x;i<=(y);++i) 
#define endl '\n'
#define INF 1e18
#define pb push_back
#define pob pop_back
#define pf push_front
#define pof pop_front 
#define fi first
#define se second
#define lcm(x,y) x/__gcd(x,y)*y
#define ull unsigned long long
#define prr make_pair
#define pii pair<int,int> 
#define gt(s) getline(cin,s)
#define at(x,y) for(const auto &x:y)
#define ff fflush(stdout)
#define mt(x,y) memset(x,y,sizeof(x))
#define idg isdigit
#define fp(s) string ssss=s;freopen((ssss+".in").c_str(),"r",stdin);freopen((ssss+\
".out").c_str(),"w",stdout);
#define sstr stringstream 
#define all(x) x.begin(),x.end()
#define mcy(a,b) memcpy(a,b,sizeof(b))
#define ui unsigned
#define si signed
#define eb emplace_back
#define pff(x) ((x)*(x))
#define eush emplace
#define double long double
#define pdi pair<double,int>
#ifdef __unix__
#define gc getchar_unlocked
#else
#define gc _getchar_nolock
#endif
#ifdef __unix__
#define pc putchar_unlocked
#else
#define pc _putchar_nolock
#endif
using namespace std;
const int N=505;
bool vis[N][N][2][2];
si main(){
	fst;
	int n,m,q;
	cin>>n>>m>>q;
	rep(i,1,n){
		string s;
		cin>>s;
		s=' '+s;
		rep(j,1,m)
			rep(k,1,m) vis[j][k][s[j]^'0'][s[k]^'0']=1;
	}
	rep(i,1,q){
		string s;
		cin>>s;
		s=' '+s; 
		bool flag=1;
		rep(j,1,m)
			rep(k,1,m) flag&=vis[j][k][s[j]^'0'][s[k]^'0'];
		if(flag) cout<<"Yes"<<endl;
		else cout<<"No"<<endl;
	}
	return 0;
} 
```
:::::

---

### 题解 2：[ARC227D] Median of Binary Strings

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-08-26 08:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jmpp8y67

场上完全不会这题。。。感觉这题很难啊。。。

### 思路：

考虑找性质，对于 $T_1, T_2, T_3$，变换出来的字符串 $S$，考虑它的任意两位 $x, y$，显然 $T_i$ 中有至少两个的第 $x$ 位和 $S_x$ 相同，然后考虑这两个串的第 $y$ 位，显然它俩至少存在一个和 $S_y$ 相同，因为如果都不同的话，变换后应该是 $S_y \oplus 1$。

于是得出结论，对于一个变换出来的字符串 $S$，必然满足前面对于其的任意两位 $x, y$，$T_i$ 中都存在一个 $x, y$ 位和 $S$ 相同的字符串；如果 $T_i$ 不是初始字符集，那就继续往前推，选择它的两位找上一个 $T_i'$ 使得 $x, y$ 位相同，总能找到初始字符串集的一个。

于是，只需要在初始的 $n$ 个 $S_i$ 中存在 $x, y$ 位都相同的即可，显然这是必要的；实际上这也是充要的；容易数学归纳法证明：

- 设我们可以复原还原出 $\le n$ 个固定位置。

- 当 $n = 3$ 时，设要还原 $abc$，那么由于上面结论，存在 $abX, Xbc, aXc$ 这三个串，操作后就是 $abc$（这里 $X$ 通配符，即任意字符都行）。

- 对于 $n > 3$，设要还原 $[a_1, \cdots, a_n]$，考虑先还原 $[a_1, X, a_2, \cdots, a_n], [a_1, a_2, X, a_3, \cdots, a_n], [X, a_2, \cdots, a_n]$，然后再操作这三个就可以得到答案。

于是得证；直接扫一遍 $x, y$ check 即可，时间复杂度位 $O((n + q)m^2)$。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define fi first
#define se second
#define lowbit(x) x & (-x)
using namespace std;
typedef long long ll;
const int N = 505;
inline ll read(){
	ll x = 0, f = 1;
	char c = getchar();
	while(c < '0' || c > '9'){
		if(c == '-')
		  f = -1;
		c = getchar();
	}
	while(c >= '0' && c <= '9'){
		x = (x << 1) + (x << 3) + (c ^ 48);
		c = getchar();
	}
	return x * f;
} 
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
	  write(x / 10);
	putchar(x % 10 + '0');
}
int n, m, q;
char s[N];
bool chk[N][N][2][2];
int main(){
	n = read(), m = read(), q = read();
	for(int i = 1; i <= n; ++i){
		scanf("%s", s + 1);
		for(int l = 1; l <= m; ++l)
		  for(int r = l; r <= m; ++r)
		    chk[l][r][s[l] - '0'][s[r] - '0'] = 1;
	}
	while(q--){
		scanf("%s", s + 1);
		bool flag = 1;
		for(int l = 1; l <= m; ++l)
		  for(int r = l; r <= m; ++r)
		    flag &= chk[l][r][s[l] - '0'][s[r] - '0'];
		if(!flag){
			puts("No");
			continue;
		}
		puts("Yes");
	}
	return 0;
}
```

---

### 题解 3：AT_arc227_d [ARC227D] Median of Binary Strings

- 作者：ANDER_（UID 1226854）
- 发布时间：2026-09-02 10:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bkgzvddh

结论题。

假设选择 $S_1,S_2,S_3$，按照题意操作得到 $T$。考察 $T$ 中的任意两位 $i,j$，容易发现 $S_1,S_2,S_3$ 三者中至少有一个，满足 $i,j$ 两位都与 $T$ 的这两位相同。证明是简单的。若 $S_1,S_2,S_3$ 有不是原字符串的，发现也能规约到原字符串上。

也就是说，若 $T$ 合法，则对于任意的 $i,j$，在原字符串中至少有一个字符串 $S$，满足 $S_i = T_i,S_j = T_j$。

实际上这是充要的，假设要合出 $\tt abc$，根据条件存在 $\tt xbc, axc, abx$，直接操作。否则化为三个子问题递归构造即可。

时间复杂度 $\Theta(n^3)$。

``` cpp
#include <bits/stdc++.h>
#define endl '\n'
// #define MSOD

using namespace std;
using ll = long long;

const int N = 5e2 + 5;

int n, m, q;
bool ok[N][N][4];
string s[N];

void TEST() {
	cin>>n>>m>>q;
	for(int i = 1 ; i <= n ; i ++) cin>>s[i], s[i] = " " + s[i];
	for(int i = 1 ; i <= n ; i ++) {
		for(int j = 1 ; j <= m ; j ++) {
			for(int k = 1 ; k <= m ; k ++) {
				int u = s[i][j] - '0', v = s[i][k] - '0';
				ok[j][k][u * 2 + v] = true;
			}
		}
	}
	while(q --) {
		string t;
		cin>>t;
		t = " " + t;
		bool ans = true;
		for(int i = 1 ; i <= m ; i ++) {
			for(int j = 1 ; j <= m ; j ++) {
				int u = t[i] - '0', v = t[j] - '0';
				ans &= ok[i][j][u * 2 + v];
			}
		}
		cout<<(ans ? "Yes" : "No")<<endl;
	}
	return;
}

signed main() {
	ios::sync_with_stdio(false), cout.tie(0), cin.tie(0);
	int TC = 1;
#ifdef MSOD
	cin>>TC;
#endif
	while(TC --) TEST();
	return 0;
}

```

---

### 题解 4：题解：AT_arc227_d [ARC227D] Median of Binary Strings

- 作者：wzr0507（UID 961007）
- 发布时间：2026-08-31 15:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ohol6j65

将询问转换为：操作出全 $1$ 串。逐列考虑。

假设已经构造出前 $i$ 列全为 $1$ 的串，设为 $S$，考虑将第 $i+1$ 变为 $1$。两个串如果或起来前 $i$ 位全 $1$，且这两个串的第 $i+1$ 位都是 $1$，那么将它们与 $S$ 操作即可使第 $i+1$ 变成 $1$。（考场写这个 WA 了）

这么构造不够优秀。考虑所有第 $i+1$ 位为 $1$ 的串，显然只要不为 $1$ 就肯定没用。任意两个满足该条件的两个串与 $S$ 操作，即可使得他们的或出现，因此可以将所有串全部取或。如果或起来不能满，那么一定有一位全是 $0$，显然不合法。

总结一下，如果对任意 $i$，都满足将第 $i$ 列为 $1$ 的串或起来前 $i-1$ 位都是 $1$，那么合法。使用 bitset 优化即可 $O(\frac{n^4}{w})$。

[AC code](https://atcoder.jp/contests/arc227/submissions/78477980)

---

### 题解 5：题解：AT_arc227_d [ARC227D] Median of Binary Strings

- 作者：#SUSPENDED#（UID 1380753）
- 发布时间：2026-09-03 12:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e6ebqly4

竟然还能交题解，水一发。

## 思路

对于每一位，新字符串的值是三个字符串该位值的多数投票：
- 如果至少两个是 $1$，结果就是 $1$
- 如果至少两个是 $0$，结果就是 $0$

我们考虑任意两个位置 $i$ 和 $j$，看初始字符串集合中这两个位置的取值关系，大致分为 $3$ 种情况。

**情况一：位置 $i$ 为 $1$ 时，位置 $j$ 一定也为 $1$**

初始所有字符串中，不存在某个字符串在第 $i$ 位是 $1$ 但第 $j$ 位是 $0$。这个性质在操作后会保持：因为如果三个字符串都满足这个性质，多数投票的结果也满足。

所以如果询问字符串在第 $i$ 位是 $1$ 但第 $j$ 位是 $0$，就不可能得到。

**情况二：位置 $i$ 和位置 $j$ 不能同时为 $1$**

初始所有字符串中，不存在某个字符串同时在第 $i$ 位和第 $j$ 位都是 $1$。这个性质在操作后也会保持：因为如果三个字符串都满足这个性质，多数投票的结果也满足。

所以如果询问字符串在第 $i$ 位和第 $j$ 位同时为 $1$，就不可能得到。

**情况三：位置 $i$ 和位置 $j$ 不能同时为 $0$**

初始所有字符串中，不存在某个字符串同时在第 $i$ 位和第 $j$ 位都是 $0$。同样这个性质在操作后也保持。

所以如果询问字符串在第 $i$ 位和第 $j$ 位同时为 $0$，就不可能得到。

对于每个询问字符串，检查所有位置对 $(i, j)$：
- 如果初始字符串中位置 $i$ 为 $1$ 时位置 $j$ 必为 $1$，但询问中 $T_i = 1, T_j = 0$，则无法得到
- 如果初始字符串中位置 $i$ 和 $j$ 从不同时为 $1$，但询问中 $T_i = T_j = 1$，则无法得到
- 如果初始字符串中位置 $i$ 和 $j$ 从不同时为 $0$，但询问中 $T_i = T_j = 0$，则无法得到

这里位置的预处理可以用bitset优化一下。

## 代码实现

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
bitset<505> v[505], al;
bool sub[505][505], dis[505][505], cov[505][505];
int t[505];
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int n, m, q;
	cin >> n >> m >> q;
	for (int i = 0; i < n; i++) {
		al.set(i);
	}
	for (int i = 1; i <= n; i++) {
		string s;
		cin >> s;
		for (int j = 1; j <= m; j++) {
			if (s[j - 1] == '1') {
				v[j].set(i - 1);
			}
		}
	}
	for (int i = 1; i <= m; i++) {
		for (int j = 1; j <= m; j++) {
			if (((v[i] & (~v[j]))&al).none()) {
				sub[i][j] = 1;
			}
			if (((v[i]&v[j])&al).none()) {
				dis[i][j] = 1;
			}
			if (((~(v[i] | v[j]))&al).none()) {
				cov[i][j] = 1;
			}
		}
	}
	while (q--) {
		string s;
		cin >> s;
		for (int i = 1; i <= m; i++) {
			t[i] = s[i - 1] - '0';
		}
		bool flag = 1;
		for (int i = 1; i <= m; i++) {
			for (int j = 1; j <= m; j++) {
				if (sub[i][j] && t[i] > t[j]) {
					flag = 0;
				}
				if (dis[i][j] && t[i] == 1 && t[j] == 1) {
					flag = 0;
				}
				if (cov[i][j] && t[i] == 0 && t[j] == 0) {
					flag = 0;
				}
			}
		}
		if (flag) {
			cout << "Yes" << endl;
		} else {
			cout << "No" << endl;
		}
	}
	return 0;
}
```

---

### 题解 6：题解：【ARC227】D - Median of Binary Strings

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-08-17 08:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n07q8zap

# 题解：ARC227 - D

题面：[Median of Binary Strings](https://atcoder.jp/contests/arc227/tasks/arc227_d)。

## 解题思路

先分析一下操作：选 $3$ 个字符串 $A, B, C$，第 $i$ 位是在 $A, B, C$ 中的第 $i$ 位至少出现 $2$ 次的字符。

把它拆分一下，取任意两个位置 $i, j$，此时 $(i, j)$ 这个组合只会有 $4$ 种情况：$(0, 0), (0, 1), (1, 0), (1, 1)$，选其中 $3$ 种（即去掉 $1$ 种）进行操作，因为在这 $3$ 种中操作一定不会是去掉的那 $1$ 种，所以操作后一定是原来选的 $3$ 种中的一个。

也就是说，对于一个 $T$，如果存在 $i, j$ 使得 $(T_i, T_j)$ 在原来的所有 $S_x (x = 1 \sim N)$ 中都没有出现过，那么 $T$ 一定构造不出来。

所以如果所有 $(T_i, T_j)$ 都在原来的任意 $S_x$ 中出现过，那 $T$ 就可以构造出来。因为既然已经满足所有 $(T_i, T_j)$ 都出现过，那么令 $x, y, z = 1 \sim M$，此时只需要把 $S$ 中任意满足 $(A_x, A_y) = (T_x, T_y), (B_x, B_z) = (T_x, T_z), (C_y, C_z) = (T_y, T_z)$ 的三个字符串 $A, B, C$ 进行一次操作就可以了，最终就可以逐步完善为 $T$。

因为要标记每一个组合，因此时间复杂度为 $O((N + Q) \times M^2)$。

## 代码实现

```cpp line-numbers
#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    int n, m, times;
    cin >> n >> m >> times;
    // 记录所有出现的组合，第三维表示四种组合情况
    vector<vector<array<bool, 4>>> fg(m, vector<array<bool, 4>>(m));
    for (int k = 0; k < n; k++) {
        string s; cin >> s;
        for (int i = 0; i < m; i++)
        for (int j = 0; j < m; j++) {
            fg[i][j][(s[i] - '0') * 2 + s[j] - '0'] = true;
        }
    }
    for (int k = 0; k < times; k++) {
        string s; cin >> s;
        for (int i = 0; i < m; i++)
        for (int j = 0; j < m; j++) {
            if (!fg[i][j][(s[i] - '0') * 2 + s[j] - '0']) {
                cout << "No" << endl;
                goto nxt;
            }
        }
        cout << "Yes" << endl; nxt:;
    }
    return 0;
}
```

---

