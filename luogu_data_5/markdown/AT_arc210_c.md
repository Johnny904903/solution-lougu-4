# AT_arc210_c [ARC210C] Fair Coin Partition

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 高精度
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc210_c

## 题目描述

共有 $N$ 种硬币。对于 $0 \leq i \leq N-1$，第 $i+1$ 种硬币的面值为 $10^i$，你拥有 $A_i$ 枚这种硬币。

你打算将这些硬币分给 $M$ 个人。要求每个人分到的硬币总价值相等。可以有硬币不被分配。

请你求出每个人可以分到的最大总价值。

给定 $T$ 组测试数据，请分别求解。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每组测试数据格式如下：

> $N \; M$  
> $A_0 \; A_1 \; \ldots \; A_{N-1}$

## 输出格式

对于每组测试数据，输出每个人可以分到的最大总价值。

## 样例

### 样例输入 #1

```text
5
3 1
123 456 789
3 1000
123 456 789
2 3
6 14
2 3
11 14
30 4
15 9 2 66 23 2 4 1 1 32 4 80 9 10 47 14 8 7 3 16 2 39 77 4 4 2 38 64 1 2
```

### 样例输出 #1

```text
83583
0
42
50
19401302040124704218001124023
```

## 提示

### 样例解释 1

- 对于第一组数据，如果将所有硬币都分给一个人，则每个人可以分到的总价值为 $123 \times 10^0 + 456 \times 10^1 + 789 \times 10^2 = 83583$。
- 对于第二组数据，只能让每个人都分到 $0$ 元的硬币。
- 对于第三组数据，每个人可以分到 $42$ 元，具体分配如下：
    - 第 $1$ 个人分到 $2$ 个面值为 $10^0$ 的硬币，以及 $4$ 个面值为 $10^1$ 的硬币。
    - 第 $2$ 个人分到 $2$ 个面值为 $10^0$ 的硬币，以及 $4$ 个面值为 $10^1$ 的硬币。
    - 第 $3$ 个人分到 $2$ 个面值为 $10^0$ 的硬币，以及 $4$ 个面值为 $10^1$ 的硬币。
- 对于第四组数据，每个人可以分到 $50$ 元，具体分配如下：
    - 第 $1$ 个人分到 $0$ 个面值为 $10^0$ 的硬币，以及 $5$ 个面值为 $10^1$ 的硬币。
    - 第 $2$ 个人分到 $0$ 个面值为 $10^0$ 的硬币，以及 $5$ 个面值为 $10^1$ 的硬币。
    - 第 $3$ 个人分到 $10$ 个面值为 $10^0$ 的硬币，以及 $4$ 个面值为 $10^1$ 的硬币。

### 数据范围

- $1 \leq T \leq 10^5$
- $1 \leq N \leq 2 \times 10^5$
- $1 \leq M \leq 10^9$
- $0 \leq A_i \leq 10^9$
- 所有测试数据中 $N$ 的总和不超过 $2 \times 10^5$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_arc210_c [ARC210C] Fair Coin Partition

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2025-11-22 19:34
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/xgc9xt29

听说有人觉得这题是巨大高精度题，可我觉得思路挺顺的啊，30 行一发过。（我们一定要想清楚再写代码！）

依照高精度的思想，最大化平分硬币数应当贪心地从高位到低位每次贪心能取多大取多大。考虑到本题每种值的硬币数量较多，故先从低位到高位做进位操作。接下来，由于 $m$ 较小，直接考虑做高精除以低精状物，但显然硬压位会非常史，我们无需把每位压至一位数，每位正常计算，下传时 $\times 10$ 即可。但此时需要注意一点，关于向低位下传时，不能按照朴素高精除以低精处理，因为我们不能把面值大的拆成小面值用，故我们进位时额外记录一下最多下传的量，每次对余数和这个最大量取 $\min$ 下传即可。这些实现起来都是平凡的。

::::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m,a[200010],_max[200010],ys[200010],zy[200010],ans[200010];
long long cnt,cntt;
signed main()
{int t;cin>>t;
 while(t--)
 {cin>>n>>m;cnt=cntt=0;
  for(int i=1;i<=n;i++)
  {cin>>a[i];
   ys[i-1]=cnt%10;
   zy[i]=cnt/10;//最多把 zy 下传
   cnt=cnt/10+a[i];
  }
  ys[n]=cnt;
  //注意到有些传不下去
  for(int i=n;i>=1;i--)
  {ans[i]=ys[i]/m;
   ys[i-1]+=min(zy[i],ys[i]%m)*10;//if(ys[i]<m)
  }
  bool ac=false;
  for(int i=n;i>=1;i--)
  {if(ans[i]==0&&ac==false) continue;
   ac=true;cout<<ans[i];
  }
  if(ac==false) cout<<0;
  cout<<'\n';
 }
}

---

### 题解 2：ARC210C

- 作者：Register_int（UID 406941）
- 发布时间：2025-11-16 23:03
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/e7jru0y8

有一个显然贪心：从大往小贪，不够分的去找小的补。但是你发现一个致命的问题。比如下面这组数据：

```
1
114514 2
9 9 9 9 9 9 ... 9 1
```

你发现，每次去判断是否要找小的补，都可能把它前面遍历一遍。该如何解决？

一个自然的想法是预处理。设 $b_i$ 表示：前 $i$ 种硬币最多能凑成几个权值为 $10^i$ 的硬币。那么判断时直接比较即可。

但这又引出一个新的问题：我如果确定了可以凑，那么我会对前面的硬币数量造成一些修改。如何动态维护？可以发现：若能够凑，假设用于凑 $i$ 的硬币是 $j\sim i$ 的硬币。那么 $j+1\sim i$ 的硬币一定都被用光了，所以我们只在意 $b_{0\sim j-1}$。这意味这**根本不需要对 $b$ 进行修改！**

直接执行一遍贪心过程，可以得出每种硬币的使用次数 $c_i$。用高精度计算 $\sum c_i\times 10^i$ 即可。注意，这里要从小往大加，才能保证进位次数不退化到 $\mathcal{O}(n^2)$。

总时间复杂度 $O(n)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 2e5 + 10;

int T, n, m, a[MAXN], b[MAXN], c[MAXN], ans[MAXN << 1];

int main() {
	for (scanf("%d", &T); T--; ) {
		scanf("%d%d", &n, &m);
		for (int i = 0; i < n; i++) scanf("%d", &a[i]);
		b[0] = a[0];
		for (int i = 1; i < n; i++) b[i] = a[i] + b[i - 1] / 10;
		for (int i = n - 1; ~i; i--) {
			c[i] = a[i] / m, a[i] %= m;
			if (!a[i]) continue; ll x = m - a[i];
			if (!i || b[i - 1] / 10 < x) continue;
			c[i]++;
			for (int j = 1; j <= i; j++) {
				x *= 10;
				if (x > a[i - j]) x -= a[i - j];
				else { a[i - j] -= x, i -= j - 1; break; }
			}
		}
		for (int i = 0; i < n; i++) {
			for (int j = 0, t = 0; j < 30; j++) {
				int x = c[i] % 10; c[i] /= 10;
				ans[i + j] += x + t;
				t = ans[i + j] / 10, ans[i + j] %= 10;
			}
		}
		int hb = n + 30;
		for (; !ans[hb] && hb > 0; hb--);
		for (int i = hb; ~i; printf("%lld", ans[i--])); puts("");
		for (int i = 0; i <= hb; i++) ans[i] = 0;
	}
}
```

---

### 题解 3：题解：AT_arc210_c [ARC210C] Fair Coin Partition

- 作者：zhangzirui66（UID 1137373）
- 发布时间：2026-07-04 15:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4sorp6zd

容易发现小硬币可以合成大的，但大的不能拆成小的。

但是为了好处理，我们还是先把小硬币合成大的，并记录合了多少个，最后还回来的时候不能超过这个值。

然后从大到小分，分剩下的还回去，注意存储答案用高精。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int inf = 0x3f3f3f3f3f3f3f3f;
int n, m, a[1000005], t[1000005], ans[1000005];
void Solve(int Case){
	cin >> n >> m;
	for(int i = 1; i <= n + 100; i ++){
		ans[i] = 0;
	}
	for(int i = 1; i <= n; i ++){
		cin >> a[i];
	}
	int flag = 0, maxn = 1;
	for(int i = 1; i < n; i ++){
		t[i] = a[i] / 10; // 只能还 t 个
		a[i + 1] += t[i]; a[i] %= 10;
	}
	for(int i = n; i >= 1; i --){
		int b = i, sum = a[i] / m;
		while(sum){
			ans[b] += sum % 10;
			sum /= 10; maxn = max(maxn, b); b ++;
		}
		a[i - 1] += min(a[i] % m, t[i - 1]) * 10;
	}
	for(int i = maxn; i >= 1; i --){
		cout << ans[i];
	}
	cout << "\n";
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	long long t = 1;
	 cin >> t;
	for(int i = 1; i <= t; i ++){
		Solve(i);
	}
	return 0;
}
```

---

### 题解 4：题解：AT_arc210_c [ARC210C] Fair Coin Partition

- 作者：Qiuliyang（UID 1303297）
- 发布时间：2026-09-21 15:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1b1wg3jb

# 题解：AT_arc210_c [ARC210C] Fair Coin Partition

## 思路

贪心地想，从高到低，每次能取多大取多大，貌似就是高精度除法。

~~但我赛时饭堂了，没想到是除法。~~

赛时思路是对于最高位 $a_n$ 来说，如果可以取到 $\lceil \frac{a_n}{m} \rceil$ 就取，否则取 $\lfloor \frac{a_n}{m} \rfloor$。然后如果需要从前面合成来凑的话，就优先用大的，因为小的更灵活。

正确性证明是简单的，如果能取 $\lceil \frac{a_n}{m} \rceil$ 但是没取，那么就会一定会“浪费”的更多。因为这是浪费了一个“$n$ 位数”，而从前面合成顶多浪费一个“$n-1$ 位数”。

## AC code

虽然思路复杂了，但是貌似更好实现了？

需要预处理出每一位最多能凑多少（代码中的 `maxn` 数组），并且在动态维护需要从下一位借多少（代码中的 `del` 数组）。

可以最后再统一处理进位，这样就能再 $\mathcal{O}(n)$ 的时间内完成。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int t,n,m,v[500005],maxn[500005],del[500005],ans[600005];
void init()
{
	for(int i = 0; i <= n; i++) del[i] = ans[i] = maxn[i] = 0;
}
signed main()
{
//	freopen("sweet2.in","r",stdin);
//	freopen("print.out","w",stdout);
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin >> t;
	while(t--)
	{
		init();
		cin >> n >> m;
		for(int i = 1; i <= n; i++)
		{
			cin >> v[i];
		}
		for(int i = 1; i <= n; i++)
		{
			maxn[i] = maxn[i-1]/10+v[i];
//			cout << maxn[i] << " ";
		}
//		cout << endl;
		for(int i = n; i >= 1; i--)
		{
//			cout << del[i] << " ";
			if(del[i] <= v[i]) v[i] -= del[i];
			else
			{
				//赛时这两行写反调了 inf 小时
				del[i-1] = (del[i]-v[i])*10;
				v[i] = 0;
			}
			if(v[i] % m == 0) ans[i] += v[i]/m;
			else if(maxn[i-1]/10 >= (m-v[i]%m))
			{
				ans[i] += v[i]/m+1;
				del[i-1] = 10*(m-v[i]%m);
			}
			else ans[i] += v[i]/m;
		}
//		cout << endl;
		for(int i = 1; i < n; i++)
		{
			ans[i+1] += ans[i]/10;
			ans[i] %= 10;
		}
		while(ans[n] > 10)
		{
			ans[n+1] = ans[n]/10;
			ans[n] %= 10;
			n++;
		}
		while(n > 1 && !ans[n]) n--;
		for(int i = n; i >= 1; i--) cout << ans[i];
		cout << '\n';
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc210_c [ARC210C] Fair Coin Partition

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-31 15:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vzcq7rsz

## Solution

贡献系数是 $10^i$，所以你从高位往低位贪心，不够了就用低位补足，保证当前位最大化，显然是对的，因为留给后面的位一定不会更优。

所以说一开始对于低位的数，每 $10$ 个就合并到高位。每一个高位能用的都用完了之后，还需要返还给低位，需要记一下每一位借给高位的个数 $b_i$，返还的数量不得大于 $b_i$。

实际上这样这道题就做完了，但是答案很大，需要高精度。

如果你突然脑抽了，可能就会像我一样封装一个高精度类然后存答案，这样写起来非常史而且容易 MLE。实际上你第 $i$ 种硬币分 $x$ 个，就是在答案的第 $i$ 位加上 $x$，处理一下进位，一个数组即可。

## Code

很短。

```cpp
// Code By CommandSR (uid 844860)
#include <bits/stdc++.h>
#define int long long
#define F(i,a,b) for (int i=(a);i<=(b);++i)
#define D(i,a,b) for (int i=(a);i>=(b);--i)
using namespace std;
void ckmax(int &x,int y) {x=(x>y)?(x):(y);}
int n, m, a[1000005], b[1000005], ans[1000005], l;
void sol() {
	cin >> n >> m; l = 0;
	F(i, 1, n) cin >> a[i];
	F(i, 1, n-1) a[i+1] += (b[i] = a[i] / 10), a[i] %= 10;
	D(i, n, 1) {
		ans[i] += a[i] / m, a[i-1] += (min(b[i-1], a[i] % m)) * 10;
		if (!l && ans[i]) l = i;
	}
	F(i, 1, l) {
		ans[i+1] += ans[i] / 10, ans[i] %= 10;
		if (i == l && ans[i+1]) ++l;
	}
	D(i, (!l ? 1 : l), 1) cout << ans[i], ans[i] = 0;
	cout << '\n';
}
signed main() {
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0); int T = 1; cin >> T; F(_, 1, T) sol();
	return 0;
}
```

---

