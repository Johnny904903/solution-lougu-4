# AT_arc055_c [ARC055C] ABCAC

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc055_c

## 题目描述

有一个字符串 $s$，你需要找到所有满足如下拆分方法的方法总数：

你需要将 $s$ 分成 $5$ 个字符串，使得第 $1$ 个字符串和第 $4$ 个字符串完全相同，都是 $A$ 字符串；第 $3$ 个字符串和第 $5$ 个字符串完全相同，都是 $C$ 字符串。第 $2$ 个字符串（即 $B$ 字符串）不做要求。

即题目标题中所说的 `ABCAC`。

## 输入格式

输入共一行：

第一行，一个字符串 $s$（$|s| \le 2\times 10^5$）。

## 输出格式

输出共一行：

第一行，一个整数，表示所有满足规则的拆分方法总数。

## 样例

### 样例输入 #1

```text
takaitai
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
aaaaaaaaaa
```

### 样例输出 #2

```text
6
```

### 样例输入 #3

```text
abcabc
```

### 样例输出 #3

```text
0
```

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_arc055_c [ARC055C] ABCAC

- 作者：chenhanzheapple（UID 895479）
- 发布时间：2025-10-07 21:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7l22vrak

前置芝士：$\operatorname{Z}$ 算法。

定义 $\operatorname{reverse}(S)$ 为字符串 $S$ 翻转后的字符串。

对于这类题我们一般会枚举（并非代码意义上的枚举）分界点。

思考该怎么将 `ABCAC` 分开处理。

如果分界点在 $B$ 和 $C$ 中间，即 `AB CAC`，那么 $C$ 是好处理的，因为 $C$ 既是 $\operatorname{reverse}(S)$ 前缀的一段前缀，也是 $\operatorname{reverse}(S)$ 前缀的一段后缀，可以用 KMP 解决，但是 $A$ 就难以处理，因此考虑更换分界点。

如果分界点在 $C$ 和 $A$ 中间，即 `ABC AC`，那么 $A$ 是好处理的，因为 $A$ 既是 $S$ 的前缀，也是 $S$ 后缀的前缀，因此可以使用 $\operatorname{Z}$ 算法解决。注意到 $C$ 既是 $\operatorname{reverse}(S)$ 的前缀，也是 $\operatorname{reverse}(S)$ 后缀的前缀，因此也可以使用 $\operatorname{Z}$ 算法解决。然后这题就做完了。

代码：

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
int n,ans;
int z[200005],rz[200005];
string s;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> s;
	n = s.size();
	s = " "+s;
	for(int i=2,p=1,r=1;i<=n;i++){
		if(i<r){
			z[i] = min(z[i-p+1],r-i);
		}
		while(s[i+z[i]]==s[1+z[i]]){
			z[i]++;
		}
		if(i+z[i]>r){
			r = i+z[i];
			p = i;
		}
	}
	s = s.substr(1);
	reverse(s.begin(),s.end());
	s = " "+s;
	for(int i=2,p=1,r=1;i<=n;i++){
		if(i<r){
			rz[i] = min(rz[i-p+1],r-i);
		}
		while(s[i+rz[i]]==s[1+rz[i]]){
			rz[i]++;
		}
		if(i+rz[i]>r){
			r = i+rz[i];
			p = i;
		}
	}
	for(int i=n/2+1;i<n-1;i++){
		ans+=max(0ll,min(z[i+1],n-i-1)+min(rz[n-i+1],n-i-1)-(n-i)+1);
	}
	cout << ans;
	return 0;
}
```

---

### 题解 2：ARC055C 题解

- 作者：Register_int（UID 406941）
- 发布时间：2023-06-14 18:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g4zh8fbp

首先将串分割为 $\verb!ABC\AC!$ 的形式，则 $\verb!A!$，$\verb!C!$ 分别为这两个串的一个公共前后缀。求出两个串的最长公共前后缀后，可以直接计算符合的方案数。前后缀跑个 exkmp 就可以了，时间复杂度 $O(n)$。

# AC 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 2e5 + 10;

inline 
void getz(char *s, int *z, int n) {
	z[1] = n;
	for (int i = 2, l = 0, r = 0; i <= n; i++) {
		if (i <= r) z[i] = min(z[i - l + 1], r - i + 1);
		for (; i + z[i] <= n && s[i + z[i]] == s[z[i] + 1]; z[i]++);
		if (i + z[i] - 1 > r) l = i, r = i + z[i] - 1;
	}
}

int z1[MAXN], z2[MAXN];

int n; char s[MAXN], t[MAXN];

ll ans;

int main() {
	scanf("%s", s + 1), n = strlen(s + 1);
	for (int i = n; i; i--) t[i] = s[n - i + 1];
	getz(s, z1, n), getz(t, z2, n);
	for (int i = 2; i <= n; i++) {
		if (i - 1 <= n - i + 1) continue;
		z1[i] = min(z1[i], n - i), z2[n - i + 2] = min(z2[n - i + 2], n - i);
		ans += max(0, z1[i] + z2[n - i + 2] - n + i);
	}
	printf("%lld", ans);
}
```

---

