# CF44H Phone Number

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF44H

## 题目描述

唉，找到真爱并不容易。Masha 目前还没有成功。她的朋友 Dasha 告诉了 Masha 一种通过算命术（arithmancy）来确定她“白马王子”电话号码的方法。

这个电话号码通过如下方式“占卜”出来。首先，Masha 要写下自己的电话号码。例如，假如 Masha 的电话号码是 $12345$。接着，她需要在自己号码的第一个数字下面写下自己最喜欢的一个数字（$0$ 到 $9$ 之间）。这个数字将成为所求电话号码的第一个数字。例如，Masha 最喜欢的数字是 $9$。第二位数字通过 Masha 号码的第二位和已经写下的“白马王子”号码的第一位的“半和”（即平均值）确定。在本例中，平均值为 $(2+9)/2=5.5$。Masha 可以根据自己的意愿对结果向上或向下取整。例如，她选择 $5$。将得到的数字写在自己的原号码下后，Masha 用相同的方法继续计算第三位，也就是取第三位原号码与新号第二位的平均值。本例结果为 $(5+3)/2=4$。此时结果是唯一的。因此，第 $i$ 位始终由 Masha 号码的第 $i$ 位和新号码的第 $i-1$ 位的平均值确定。如有需要，Masha 可以向上或向下取整。例如，她可能得到：

$$
12345\\
95444
$$

然而，当 Masha 尝试看这个号码时，她很失望：事实证明，这个号码不可用或不在服务区。但 Masha 不会放弃。也许她选择的取整方式或者起始第一位不对。因此，她会持续计算出所有可能的新号码，并尝试拨打。你的任务是统计 Masha 最终总共会拨打多少个号码（除了可能是她自己原有的号码以外）。

## 输入格式

第一行是一个非空的仅由数字 $0$ 到 $9$ 组成的数字串——Masha 的电话号码。该数字串长度不超过 $50$。

## 输出格式

输出一个整数，代表 Masha 最终会拨打的所有可能电话号码的数量。

## 样例

### 样例输入 #1

```text
12345
```

### 样例输出 #1

```text
48
```

### 样例输入 #2

```text
09
```

### 样例输出 #2

```text
15
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：CF44H Phone Number

- 作者：txrw（UID 684243）
- 发布时间：2025-09-22 19:53
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/5z1piq16

# CF44H 题解

### DP

设 $f_{i,j}$ 表示前 $i$ 位，最后一位的数字为 $j$ 的方案数。

### 转移方程：

$f_{i,j}=f_{i-1,2 \times j-a_{i-1}-1}+f_{i-1,2 \times j-a_{i-1}}+f_{i-1,2 \times j-a_{i-1}+1}$

考虑生成自己时答案需减。

将字符串转化为数组，可以发现若不相同，需要保证只要有连续两个数字的绝对值 $\ge 1$。

最后将答案累加即可。

### Code:
```
#include <bits/stdc++.h>
using namespace std;
#define int long long//注意开 long long

inline int read(){
    int x=0,f=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
    while(ch>='0'&&ch<='9')x=x*10+ch-'0',ch=getchar();
    return x*f;
}//快读

const int N=65;
int n,ans,f[N][15],a[N];
char c[N];

inline int dfs(int x,int lst){
    if(x==n) return 1;
    if(~f[x][lst]) return f[x][lst];
    int flag=a[x+1]+lst;
    int ans=dfs(x+1,flag/2);
    if(flag&1) ans+=dfs(x+1,flag/2+1);//判断取整
    return f[x][lst]=ans;
}//记忆化搜索实现

signed main(){
    cin>>(c+1);
    n=strlen(c+1);
    if(n==1) {
        cout<<"9\n";
        return 0;
    }
    for(int i=1;i<=n;i++)
        a[i]=c[i]-'0';
    for(int i=2;i<=n;i++)
        if(abs(a[i]-a[i-1])>1)
            break;
        else if(i==n) ans--;
    //判断是否会生成与自己相同
    memset(f,-1,sizeof f);//初始化dp数组
    for(int i=0;i<=9;i++)
        ans+=dfs(1,i);//累加答案
    cout<<ans<<"\n";
    return 0;
}
```

---

### 题解 2：题解 CF44H 【Phone Number】

- 作者：一扶苏一（UID 65363）
- 发布时间：2018-11-23 21:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/dnl4ubye

## Solution

数数题，考虑DP。

设$f_{i,j}$是前$i$个数，第$i$个数是$j$的ans。

刷表转移显然：

$$f_{i+1,next}+=f_{i,j}$$

其中$next$是$j+a_{i+1}$的上下取整，其中$a$是原数组。

考虑那个能拼出原数就-1的限制

显然可以数位DP，设$f_{i,j,0/1}$，第三维代表前$i$位是否与原号码完全相同，但是转移比较复杂，懒癌晚期表示能不写数位DP就不写……

考虑这里没有顶上界的概念，于是我们发现可以直接用布尔量递推这一位能不能被表示为与原数码完全相同

具体的，当且仅当第$i$位是$a_i$且$i+1$位是$a_{i+1}$且$flag_i=true$时，$flag_{i+1}=true$

于是代码就变得十分好写了

## Code

```cpp
#include<cstdio>
#include<cstring>
#ifdef ONLINE_JUDGE
#define freopen(a,b,c)
#endif
#define rg register
#define ci const int
#define cl const long long

typedef long long int ll;

template <typename T>
inline void qr(T &x) {
	rg char ch=getchar(),lst=' ';
	while((ch > '9') || (ch < '0')) lst=ch,ch=getchar();
	while((ch >= '0') && (ch <= '9')) x=(x<<1)+(x<<3)+(ch^48),ch=getchar();
	if(lst == '-') x=-x;
}

namespace IO {
	char buf[120];
}

template <typename T>
inline void qw(T x,const char aft,const bool pt) {
	if(x < 0) {x=-x,putchar('-');}
	rg int top=0;
	do {IO::buf[++top]=x%10+'0';} while(x/=10);
	while(top) putchar(IO::buf[top--]);
	if(pt) putchar(aft);
}

const int maxn = 55;

char MU[maxn];
ll frog[maxn][11];
bool flag[maxn];

int main() {
	freopen("1.in","r",stdin);
	scanf("%s",MU+1);
	int n=strlen(MU+1);
	for(rg int i=1;i<=n;++i) MU[i]-='0';
	for(rg int i=0;i<10;++i) frog[1][i]=1;
	flag[1]=true;
	for(rg int i=1;i<n;++i) {
		rg int di=i+1;
		for(rg int j=0;j<10;++j) {
			int _temp=j+MU[di];
			int k=_temp>>1;
			if(_temp&1) frog[di][k]+=frog[i][j],frog[di][k+1]+=frog[i][j];
			else frog[di][k]+=frog[i][j];
			if((MU[i] == j) &&flag[i]) {
				if(MU[di] == k) flag[di]=true;
				else if((_temp&1) && (MU[di] == (k+1))) flag[di]=true;
			}
		}
	}
	rg ll ans=flag[n]?-1:0;
	for(rg int i=0;i<10;++i) ans+=frog[n][i];
	qw(ans,'\n',true);
	return 0;
}
```

## Summary

当限制较少时，可以通过递推另一个布尔量显著减少转移的讨论情况

---

### 题解 3：题解 CF44H 【Phone Number】

- 作者：Juanzhang（UID 73934）
- 发布时间：2018-07-15 13:26
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/0hf86mty

一道较明显的**dp**

**思路：**

- **dp**
  - 记搜

  - 填表

  - 刷表

$dp_{i,j}$表示前$i$位，最后一位为数字$j$的方案数

**状态转移方程：**

$dp_{i,j}=dp_{i-1,2j-a_{i-1}+1}+dp_{i-1,2j-a_{i-1}}+dp_{i-1,2j-a_{i-1}-1}$

最后的答案为$\displaystyle\sum_{i=0}^9{dp_{n,i}}$

注意判断越界

**代码**

- 记搜 - 搜索+记忆化

``` cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
const int maxn = 60;
int n;
char str[maxn];
ll ans, dp[maxn][10];

ll dfs(int now, int last) {
	if (now == n) {
		return 1;
	}
	if (~dp[now][last]) {
		return dp[now][last];
	}
	const int t = (str[now + 1] ^ 48) + last;
	return dp[now][last] = dfs(now + 1, t >> 1) + (t & 1 ? dfs(now + 1, (t >> 1) + 1) : 0);
}

int main() {
	gets(str + 1);
	n = strlen(str + 1);
	if (n == 1) {
		return puts("9"), 0;
	}
	memset(dp, -1, sizeof dp);
	for (int i = 0; i < 10; i++) {
		ans += dfs(1, i);
	}
	for (int i = 2; i <= n; i++) {
		if (abs(str[i] - str[i - 1]) > 1) {
			break;
		}
		if (i == n) {
			ans--;
		}
	}
	printf("%lld", ans);
	return 0;
}
```

- 填表 - 将已知用未知求出

``` cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
const int maxn = 60;
int n;
char str[maxn];
ll ans, dp[maxn][10];

int main() {
	gets(str + 1);
	n = strlen(str + 1);
	if (n == 1) {
		return puts("9"), 0;
	}
	fill(dp[1], dp[1] + 10, 1);
	for (int i = 2; i <= n; i++) {
		for (int j = 0; j < 10; j++) {
			int t = (j << 1) - (str[i] ^ 48);
			for (int k = -1; k < 2; k++) {
				if (t + k >= 0 && t + k < 10) {
					dp[i][j] += dp[i - 1][t + k];
				}
			}
		}
	}
	for (int i = 0; i < 10; i++) {
		ans += dp[n][i];
	}
	for (int i = 2; i <= n; i++) {
		if (abs(str[i] - str[i - 1]) > 1) {
			break;
		}
		if (i == n) {
			ans--;
		}
	}
	printf("%lld", ans);
	return 0;
}
```

- 刷表 - 用已知不断更新未知

``` cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
const int maxn = 60;
int n;
char str[maxn];
ll ans, dp[maxn][10];

int main() {
	gets(str + 1);
	n = strlen(str + 1);
	if (n == 1) {
		return puts("9"), 0;
	}
	fill(dp[1], dp[1] + 10, 1);
	for (int i = 1; i < n; i++) {
		int x = str[i + 1] ^ 48;
		for (int j = 0; j < 10; j++) {
			dp[i + 1][j + x >> 1] += dp[i][j];
			if (j + x & 1) {
				dp[i + 1][j + x + 1 >> 1] += dp[i][j];
			}
		}
	}
	for (int i = 0; i < 10; i++) {
		ans += dp[n][i];
	}
	for (int i = 2; i <= n; i++) {
		if (abs(str[i] - str[i - 1]) > 1) {
			break;
		}
		if (i == n) {
			ans--;
		}
	}
	printf("%lld", ans);
	return 0;
}
```

---

### 题解 4：题解：CF44H Phone Number

- 作者：Slclcc（UID 736496）
- 发布时间：2025-05-21 15:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j0r91thx

## Solution

定义：设 $dp_{i,j}$ 表示前 $i$ 位，第 $i$ 位的数字为 $j$ 时的方案数。

答案：$dp_{n,i}$ 的总和。

状态转移：$dp_{i,j} = dp_{2\times j - s_i - 1} + dp_{2\times j - s_i} + dp_{2\times j-s_i+1}$。

其中，$2\times j - s_i - 1$ 上取整，$2\times j - s_i$ 表示整除，$2\times j-s_i + 1$ 表示下取整。

注意边界问题，`long long`，以及判断是否会生成自己。我们会发现，字符串中连续两个字符绝对值大于 $1$，就绝对不会生成自己。

```c++
#include <bits/stdc++.h>
#define int long long

using namespace std;

int dp[55][15];
string s;

signed main() {
  cin >> s;
  s = ' ' + s;
  for (int i = 0; i <= 9; i++) {
    dp[1][i] = 1;
  }
  for (int i = 2; i < s.size(); i++) {
    for (int j = 0; j <= 9; j++) {
      if (2 * j - (s[i] - '0') + 1 < 0 || 2 * j - (s[i] - '0') - 1 > 9)
        continue;
      dp[i][j] = (2 * j - (s[i] - '0') - 1 < 0 || 2 * j - (s[i] - '0') - 1 > 9 ? 0 : dp[i - 1][2 * j - (s[i] - '0') - 1]) + (2 * j - (s[i] - '0') < 0 || 2 * j - (s[i] - '0') > 9 ? 0 : dp[i - 1][2 * j - (s[i] - '0')]) + (2 * j - (s[i] - '0') + 1 < 0 || 2 * j - (s[i] - '0') + 1 > 9 ? 0 : dp[i - 1][2 * j - (s[i] - '0') + 1]);
    }
  }
  int sum = 0;
  for (int i = 0; i <= 9; i++) {
    sum += dp[s.size() - 1][i];
  }
  for (int i = 2; i < s.size(); i++) {
    if (abs((s[i] - '0') - (s[i - 1] - '0')) > 1) {
      cout << sum;
      return 0;
    }
  }
  cout << sum - 1;
  return 0;
}
```

---

### 题解 5：题解：CF44H Phone Number

- 作者：zzmbj（UID 1640052）
- 发布时间：2025-11-26 17:30
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/auc1boi8

## [CF44H](https://codeforces.com/problemset/problem/44/H) [Phone Number](https://www.luogu.com.cn/problem/CF44H)

管理员大大辛苦了！求求过一下/kel

### 题意

一个电话号码 $a_1,a_2,\cdots,a_n$，根据规则生成一个不与 $a$ 完全相同的号码 $b_1,b_2,\cdots,b_n$。

生成规则：第一个数字从 $0\sim 9$ 中任选一个，当 $i>1$ 时，$b_i\gets \lfloor \frac{a_i+b_{i-1}}{2}\rfloor$ 或 $b_i\gets \lceil \frac{a_i+b_{i-1}}{2}\rceil$，计算可以生成多少个新的号码。

### 思路

对于每个位置 $i$ 和可能的数字 $j$，前一位数字 $k$ 需要满足：

- $k=2\times j-a$（整除情况）
- $k=2\times j+1-a$（向上取整）
- $k=2\times j-1-a$（向下取整）

如果 $k$ 不是数字就不累加，否则 RE。

#### 特判

如果相邻数字差小于 $1$，说明 $a$ 能生成自己，给答案减 $1$ 即可。

### 代码

::::success[code]
[submission](https://codeforces.com/contest/44/submission/350733491)
::::

---

### 题解 6：题解：CF44H Phone Number

- 作者：leo_liaocr（UID 1538960）
- 发布时间：2025-11-10 13:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nun3h9q9

## 题目大意

给定一个由数字组成的字符串 $s$（长度不超过 $50$），表示 Masha 的电话号码。需要生成一个新的电话号码，规则如下：

1. 新号码的第一位可以是 $0$ 到 $9$ 之间的任意数字
2. 对于新号码的第 $i$ 位（$i \geq 2$），由原号码的第 $i$ 位和新号码的第 $i-1$ 位的平均值确定，可以选择向上或向下取整

需要计算所有可能生成的新电话号码的数量（不包括可能是 Masha 自己原有的号码）。

## 题目分析

### 思路分析

这题~~一眼~~是一个动态规划问题。我们可以定义状态 $dp[i][j]$ 表示生成了前 $i$ 位数字，且第 $i$ 位数字为 $j$ 的方案数。

**状态转移：**
- 初始状态：$dp[1][j] = 1$，其中 $0 \leq j \leq 9$，因为第一位可以是任意数字
- 对于 $i \geq 2$，设原号码的第 $i$ 位数字为 $num$，前一位新号码的数字为 $j$：
  - 如果 $(j + num)$ 是偶数，则平均值是整数，只有一种选择：
  - $dp[i][(j+num)/2] \gets dp[i][(j+num)/2] + dp[i-1][j]$
  - 如果 $(j + num)$ 是奇数，则平均值不是整数，有两种选择（向上或向下取整）：
  - $dp[i][(j+num)/2] \gets dp[i][(j+num)/2] + dp[i-1][j]$


  - $dp[i][(j+num)/2+1] \gets dp[i][(j+num)/2+1] + dp[i-1][j]$

**特殊情况处理：**
- 最后需要检查 Masha 自己的原始号码是否可能被生成
- 只有当原号码中每两个相邻数字的差的绝对值不超过 $1$ 时，原始号码才可能被生成
- 如果原始号码可能被生成，需要从总方案数中减去 $1$

### 复杂度

- 时间复杂度：$O(n \times 10)$，其中 $n$ 是号码长度
- 空间复杂度：$O(n \times 10)$

## 代码实现

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long

int dp[55][10];  // dp[i][j] 表示前i位数字，第i位为j的方案数

signed main() {
    string s;
    cin >> s;
    int n = s.size();
    
    // 初始化：第一位可以是0-9中的任意数字
    for (int i = 0; i <= 9; i++) {
        dp[0][i] = 1;
    }
    
    // 动态规划
    for (int i = 1; i < n; i++) {
        int num = s[i] - '0';  // 原号码的第i位数字
        for (int j = 0; j <= 9; j++) {
            if ((j + num) % 2 == 1) {
                // 奇数，有两种选择
                dp[i][(j + num) / 2] += dp[i - 1][j];
                dp[i][(j + num) / 2 + 1] += dp[i - 1][j];
            } else {
                // 偶数，只有一种选择
                dp[i][(j + num) / 2] += dp[i - 1][j];
            }
        }
    }
    
    // 计算总方案数
    int sum = 0;
    for (int i = 0; i <= 9; i++) {
        sum += dp[n - 1][i];
    }
    
    // 检查原号码是否可能被生成
    bool flag = true;
    for (int i = 1; i < n; i++) {
        if (abs(s[i] - s[i - 1]) > 1) {
            flag = false;
            break;
        }
    }
    
    // 如果原号码可能被生成，需要减去1
    if (flag) {
        sum--;
    }
    
    cout << sum << endl;
    return 0;
}
```

---

### 题解 7：CF44H Phone Number 题解

- 作者：kimi0705（UID 637788）
- 发布时间：2023-06-24 18:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f0x47va0

# 思路
用 $dp_{i,j}$ 表示已经计算了前 $i$ 个字符，且第 $i$ 个字符为 $j$ 的方案数。
### Part1：基础 dp

显然的： $dp_{0,i}=1$ 。因为第一位想放什么就放什么。

其余的： $dp_{i,j}=dp_{i-1,j \times  2 - s_{i}-1}+dp_{i-1,j \times 2 - s_i}+dp_{i-1,j \times 2 - s_i+1}$
### Part2：新号码是否与原号码相同
因为：第 $i$ 个新号码 $=$（第 $i-1$ 个新号码 $+$ 第 $i$ 个老号码的和 $)\div2$ 

所以
$$\lvert s_i-(s_{i-1}+s_i)\div2\rvert\le\frac{1}{2}$$
$$\lvert s_i-s_{i-1}\rvert\le1$$
### Part3：Code
```cpp
#include <bits/stdc++.h>
using namespace std;
int dp[51][51], ans;
string s;
bool check() { // 判断是否会生成旧号码
	for (int i = 1; i <= s.size() ; i++) {
		if(abs(s[i] - s[i - 1] > 1)) return 0;
	}
	return 1;
}
int main() {
	cin >> s;
	for (int i = 0; i <= 9; i++) dp[0][i] = 1; // 初始值
	for (int i = 1; i < s.size(); i++) {
		for (int j = 0; j <= 9; j++) {
			if (0 <= j * 2 - s[i] + '0' && j * 2 - s[i] + '0' <= 9)
				dp[i][j] += dp[i - 1][j * 2 - s[i] + '0'] ;
			if (0 <= j * 2 - s[i] + '0' + 1 && j * 2 - s[i] + '0' + 1 <= 9)
				dp[i][j] += dp[i - 1][j * 2 - s[i] + '0' + 1] ;
			if (0 <= j * 2 - s[i] + '0' - 1 && j * 2 - s[i] + '0' - 1 <= 9)
				dp[i][j] += dp[i - 1][j * 2 - s[i] + '0' - 1] ;
		}
	}
	for (int i = 0; i <= 9; i++) ans += dp[s.size() - 1][i];
	cout << ans - check();
}
```

---

### 题解 8：题解：CF44H Phone Number

- 作者：HsNu1ly7_（UID 1265349）
- 发布时间：2025-08-31 12:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n0qfi7u3

## 思路

一眼计数 DP，考虑如何 DP。

这种填数的题目一般都是设前 $i$ 位，第 $i$ 位填 $j$ 的方案数。

我们设 $dp_{i , j}$ 表示前 $i$ 位，第 $i$ 位填 $j$ 的方案数。

那么根据题意，如果第 $i$ 位填 $j$ 那么第 $i - 1$ 位就可以填 $2 \times j - f_i$ 或 $2 \times j - f_i + 1$ 或 $2 \times j - f_i - 1$。

所以 $dp_{i , j} = dp_{i - 1 , 2 \times j - f_i} + dp_{i - 1 ,2 \times j - f_i + 1} + dp_{i - 1, 2 \times j - f_i - 1} $。

但是新号码可能会与原号码相同，我们要减去这种方案数。

考虑第一位不管怎么取都有一种可能会导致第一位相同，我们考虑后面 $2$ 到 $n$ 位，如果与前面一位数的差小于等于 $1$ 那么就意味着 $\frac{f_i + g_{i - 1}}{2}$ 等于 $f_i$，所以如果每一位与前面一位的差的绝对值都小于等于 $1$，那么就会产生号码相同的情况，所以答案要减 $1$。

## Code

```cpp
#include <bits/stdc++.h>
using namespace std ;
#define ll long long
string f ;
ll dp[110][20] ;
void solve (){
	cin >> f ;
	int n = f.size() ;
	for (int i = 0 ; i < 10 ; ++i) dp[0][i] = 1 ;
	for (int i = 1 ; i < n ; ++i){
		for (int j = 0 ; j < 10 ; ++j){
			int tmp = 2 * j - (f[i] - '0') ;
			if (tmp >= 0 && tmp <= 9) dp[i][j] += dp[i - 1][tmp] ;
			if (tmp - 1 >= 0 && tmp - 1 <= 9) dp[i][j] += dp[i - 1][tmp - 1] ;
			if (tmp + 1 >= 0 && tmp + 1 <= 9) dp[i][j] += dp[i - 1][tmp + 1] ;
		}
	}
	ll ans = 0 ;
	for (int i = 0 ; i < 10 ; ++i){
		ans += dp[n - 1][i] ;
	}
	int ok = 1 ;
	for (int i = 1 ; i < n ; ++i){
		if (abs (f[i] - f[i - 1]) >= 2){
			ok = 0 ;
			break ;
		}
	}
	cout << ans - ok ;
}

signed main (){
	// ios::sync_with_stdio(false) , cin.tie(0) ;
	int _ = 1 ;
	//cin >> _ ;
	while ( _-- ){solve () ;}
	return 0 ;
}
```

---

